#!/usr/bin/env python3
"""Update GitHub repository metadata in the Chinese and English README tables."""

from __future__ import annotations

import argparse
import http.client
import json
import os
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import date, datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


class RepositoryStatus(Enum):
    """Lifecycle state of an observed repository."""

    ACTIVE = "active"
    ARCHIVED = "archived"
    REMOVED = "removed"
    MOVED = "moved"


@dataclass(frozen=True)
class TableLocale:
    base_headers: tuple[str, ...]
    metadata_headers: tuple[str, ...]
    legacy_metadata_headers: tuple[str, ...]
    compact_headers: tuple[str, ...]
    active: str
    inactive: str
    no_description: str
    no_release: str
    fetch_failed: str
    deprecated: str
    unavailable: str


ZH_LOCALE = TableLocale(
    base_headers=("项目", "形态", "核心定位", "适用场景"),
    metadata_headers=("GitHub 简介", "最近更新", "最新 Release", "Stars"),
    legacy_metadata_headers=("GitHub 简介", "最近更新", "最新 Release"),
    compact_headers=("项目", "用途", "更新", "Stars"),
    active="是",
    inactive="否",
    no_description="暂无简介",
    no_release="暂无",
    fetch_failed="获取失败",
    deprecated="已废弃",
    unavailable="无法公开访问",
)
EN_LOCALE = TableLocale(
    base_headers=("Project", "Type", "Core Focus", "Best For"),
    metadata_headers=("GitHub Description", "Recently Updated", "Latest Release", "Stars"),
    legacy_metadata_headers=("GitHub Description", "Recently Updated", "Latest Release"),
    compact_headers=("Project", "Best For", "Updates", "Stars"),
    active="Yes",
    inactive="No",
    no_description="No description",
    no_release="None",
    fetch_failed="Fetch failed",
    deprecated="Deprecated",
    unavailable="Not publicly accessible",
)
TABLE_LOCALES = (ZH_LOCALE, EN_LOCALE)
ACTIVE_DAYS = 90
GITHUB_REPOSITORY_RE = re.compile(
    r"https://github\.com/(?P<owner>[A-Za-z0-9_.-]+)/(?P<repo>[A-Za-z0-9_.-]+?)(?:/)?(?=[)#\s|]|$)"
)


class GitHubAPIError(RuntimeError):
    """Raised when GitHub metadata cannot be fetched."""

    def __init__(self, message: str, *, status: int | None = None) -> None:
        super().__init__(message)
        self.status = status


@dataclass(frozen=True)
class RepositoryMetadata:
    description: str
    default_branch_committed_at: str
    release_tag: str | None
    release_published_at: str | None
    release_url: str | None
    stargazers_count: int | None = None
    status: RepositoryStatus = RepositoryStatus.ACTIVE
    new_full_name: str | None = None
    # True when the release endpoint failed transiently (5xx / rate limit /
    # network). Distinct from a 404 (definitely no release): a transient
    # failure must preserve the README's previous release value instead of
    # wiping it to "暂无".
    release_fetch_failed: bool = False


def github_request(url: str, token: str | None = None) -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "awesome-ai-reverse-engineering-readme-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    for attempt in range(3):
        request = Request(url, headers=headers)
        try:
            with urlopen(request, timeout=30) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code >= 500 and attempt < 2:
                time.sleep(2**attempt)
                continue
            message = error.reason
            try:
                payload = json.load(error)
                message = payload.get("message", message)
            except (json.JSONDecodeError, AttributeError):
                pass
            raise GitHubAPIError(
                f"GitHub API returned {error.code} for {url}: {message}",
                status=error.code,
            ) from error
        except (
            URLError,
            TimeoutError,
            ConnectionError,
            http.client.RemoteDisconnected,
            OSError,
        ) as error:
            if attempt < 2:
                time.sleep(2**attempt)
                continue
            raise GitHubAPIError(f"Could not reach GitHub API for {url}: {error}") from error

    raise AssertionError("unreachable")


def fetch_repository_metadata(
    owner: str,
    repo: str,
    *,
    token: str | None = None,
    api_base: str = "https://api.github.com",
) -> RepositoryMetadata:
    slug = f"{quote(owner, safe='')}/{quote(repo, safe='')}"

    # A 404 on the repository itself means it was deleted or made private
    # (and the token cannot see it). A 404 does not establish abandonment.
    try:
        repository = github_request(f"{api_base}/repos/{slug}", token)
    except GitHubAPIError as error:
        if error.status == 404:
            return RepositoryMetadata(
                description="",
                default_branch_committed_at="",
                release_tag=None,
                release_published_at=None,
                release_url=None,
                status=RepositoryStatus.REMOVED,
            )
        raise

    full_name = repository.get("full_name", f"{owner}/{repo}")
    archived = bool(repository.get("archived"))
    moved = full_name.lower() != f"{owner}/{repo}".lower()

    # Archived takes precedence over moved: a redirected-then-archived repo
    # is surfaced as deprecated, not silently rewritten.
    if archived:
        status = RepositoryStatus.ARCHIVED
    elif moved:
        status = RepositoryStatus.MOVED
    else:
        status = RepositoryStatus.ACTIVE

    default_branch_committed_at = ""
    release = None
    release_fetch_failed = False
    # Archived repos render the deprecated row (activity and release columns
    # are fixed), so neither endpoint is queried.
    if not archived:
        release_slug = "/".join(quote(part, safe="") for part in full_name.split("/", 1))
        default_branch = quote(repository.get("default_branch") or "HEAD", safe="")
        default_branch_commit = github_request(
            f"{api_base}/repos/{release_slug}/commits/{default_branch}",
            token,
        )
        default_branch_committed_at = default_branch_commit["commit"]["committer"]["date"]
        try:
            release = github_request(
                f"{api_base}/repos/{release_slug}/releases/latest",
                token,
            )
        except GitHubAPIError as error:
            if error.status == 404:
                # The repo genuinely has no published release.
                release = None
            else:
                # Transient (5xx / rate limit / network). Preserve the
                # already-determined archived/moved status and flag the
                # release as fetch-failed so the README keeps its previous
                # release value instead of being wiped to "暂无".
                release = None
                release_fetch_failed = True

    return RepositoryMetadata(
        description=repository.get("description") or "",
        default_branch_committed_at=default_branch_committed_at,
        release_tag=release.get("tag_name") if release else None,
        release_published_at=release.get("published_at") if release else None,
        release_url=release.get("html_url") if release else None,
        stargazers_count=repository.get("stargazers_count"),
        status=status,
        new_full_name=full_name if moved else None,
        release_fetch_failed=release_fetch_failed,
    )


def parse_markdown_row(line: str) -> list[str] | None:
    stripped = line.strip()
    if not stripped.startswith("|") or not stripped.endswith("|"):
        return None
    # This updater requires both outer delimiters; an escaped final pipe
    # belongs to the cell and must not be stripped as a closing delimiter.
    suffix = stripped[:-1]
    if (len(suffix) - len(suffix.rstrip("\\"))) % 2:
        return None
    cells: list[str] = []
    cell: list[str] = []
    backslashes = 0
    for char in stripped[1:-1]:
        if char == "|" and backslashes % 2 == 0:
            cells.append("".join(cell).strip())
            cell = []
            backslashes = 0
            continue
        cell.append(char)
        backslashes = backslashes + 1 if char == "\\" else 0
    cells.append("".join(cell).strip())
    return cells


def render_markdown_row(cells: list[str] | tuple[str, ...]) -> str:
    return "| " + " | ".join(cells) + " |"


def sanitize_cell(value: str) -> str:
    return " ".join(value.split()).replace("|", "&#124;")


def parse_github_repository(line: str) -> tuple[str, str] | None:
    match = GITHUB_REPOSITORY_RE.search(line)
    if not match:
        return None
    return match.group("owner"), match.group("repo")


def iso_date(timestamp: str) -> date:
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).astimezone(timezone.utc).date()


SEPARATOR_CELL_RE = re.compile(r"^:?-+:?$")


def is_separator_row(cells: list[str], expected_count: int) -> bool:
    """True if *cells* is a valid GFM separator row of *expected_count* columns."""
    return bool(cells) and len(cells) == expected_count and all(
        SEPARATOR_CELL_RE.fullmatch(cell) for cell in cells
    )


@dataclass(frozen=True)
class ManagedTableHeader:
    """A recognized project-table header and the width of its input separator."""

    locale: TableLocale
    source_column_count: int
    compact: bool = False


def parse_managed_table_header(
    cells: list[str],
) -> ManagedTableHeader | None:
    """Recognize a managed project-table header.

    Recognizes the compact layout and previous wide layouts. A table with
    recognizable leading columns but unexpected metadata columns is invalid.
    """
    headers = tuple(cells)
    for locale in TABLE_LOCALES:
        if headers == locale.compact_headers:
            return ManagedTableHeader(locale, len(headers), compact=True)
        if headers[:3] == locale.compact_headers[:3]:
            raise ValueError("Unexpected columns in managed project table header")
        base = locale.base_headers
        if headers[: len(base)] != base:
            continue
        full = (*base, *locale.metadata_headers)
        legacy_full = (*base, *locale.legacy_metadata_headers)
        if headers in (base, full, legacy_full):
            return ManagedTableHeader(locale, len(headers))
        raise ValueError("Unexpected columns in managed project table header")
    return None


def format_stars(count: int) -> str:
    display_count = f"{count:,}"
    badge = (
        f"https://img.shields.io/badge/%E2%98%85-{quote(display_count)}-f3c969"
        "?labelColor=30363d"
    )
    return f"![{display_count} stars]({badge})"


def release_cell(
    metadata: RepositoryMetadata,
    locale: TableLocale,
    previous_release: str | None,
    *,
    include_date: bool = True,
) -> str:
    if metadata.release_fetch_failed:
        # Keep the previous release verbatim. The workflow summary reports the failure.
        return previous_release or locale.no_release
    if metadata.release_tag and metadata.release_url and metadata.release_published_at:
        tag = sanitize_cell(metadata.release_tag)
        link = f"[{tag}]({metadata.release_url})"
        if include_date:
            return f"{link} · {iso_date(metadata.release_published_at).isoformat()}"
        return link
    return locale.no_release


def metadata_cells(
    metadata: RepositoryMetadata,
    today: date,
    locale: TableLocale = ZH_LOCALE,
    previous_release: str | None = None,
) -> tuple[str, str, str, str]:
    committed_on = iso_date(metadata.default_branch_committed_at)
    age = (today - committed_on).days
    recently_updated = age <= ACTIVE_DAYS
    activity = f"{locale.active if recently_updated else locale.inactive} · {committed_on.isoformat()}"

    release = release_cell(metadata, locale, previous_release)
    description = metadata.description or locale.no_description
    stars = (
        format_stars(metadata.stargazers_count)
        if metadata.stargazers_count is not None
        else locale.fetch_failed
    )
    return sanitize_cell(description), activity, release, stars


def deprecated_cells(
    metadata: RepositoryMetadata,
    locale: TableLocale = ZH_LOCALE,
) -> tuple[str, str, str, str]:
    """Render cells for an archived or publicly inaccessible repository.

    Old metadata is intentionally cleared so reviewers are forced to re-check the
    entry instead of trusting possibly-stale values.
    """
    inaccessible = metadata.status is RepositoryStatus.REMOVED
    status = locale.unavailable if inaccessible else locale.deprecated
    marker = f"🔒 {status}" if inaccessible else f"🗄️ {status}"
    stars = (
        format_stars(metadata.stargazers_count)
        if metadata.stargazers_count is not None
        else "—"
    )
    return marker, status, locale.no_release, stars


def mark_fetch_failure(value: str) -> str:
    return value if value.startswith("⚠️") else f"⚠️ {value}"


def compact_metadata_cells(
    metadata: RepositoryMetadata | None,
    locale: TableLocale,
    previous: list[str],
) -> tuple[str, str]:
    previous_update, previous_stars = previous or ("", "")
    if metadata is None:
        return (
            mark_fetch_failure(previous_update or locale.fetch_failed),
            previous_stars or locale.fetch_failed,
        )
    if metadata.status in (RepositoryStatus.ARCHIVED, RepositoryStatus.REMOVED):
        marker, _, _, stars = deprecated_cells(metadata, locale)
        return marker, stars

    committed_on = iso_date(metadata.default_branch_committed_at).isoformat()
    activity = f"<sub>{committed_on}</sub>"
    line_break = re.search(r"<br\s*/?>", previous_update, re.IGNORECASE)
    previous_release = previous_update[line_break.end():] if line_break else None
    release = release_cell(metadata, locale, previous_release, include_date=False)
    if release != locale.no_release:
        activity = f"{activity}<br>{release}"
    stars = (
        format_stars(metadata.stargazers_count)
        if metadata.stargazers_count is not None
        else locale.fetch_failed
    )
    return activity, stars


def replace_repository_url(cell: str, old: tuple[str, str], new_full_name: str) -> str:
    """Rewrite the GitHub URL in a table cell to point at a transferred repo."""
    pattern = re.compile(
        rf"https://github\.com/{re.escape(old[0])}/{re.escape(old[1])}(?=[)/#\s|]|$)"
    )
    return pattern.sub(f"https://github.com/{new_full_name}", cell)


def update_readme(
    content: str,
    metadata_by_repository: dict[tuple[str, str], RepositoryMetadata],
    *,
    today: date,
) -> tuple[str, int, int]:
    lines = content.splitlines(keepends=True)
    output: list[str] = []
    current_header: ManagedTableHeader | None = None
    output_headers: tuple[str, ...] = ()
    expect_separator = False
    table_count = 0
    repository_count = 0

    for original_line in lines:
        newline = "\n" if original_line.endswith("\n") else ""
        line = original_line.rstrip("\r\n")
        cells = parse_markdown_row(line)

        header = parse_managed_table_header(cells) if cells else None
        if header:
            locale = header.locale
            output_headers = (
                locale.compact_headers
                if header.compact
                else (*locale.base_headers, *locale.metadata_headers)
            )
            output.append(render_markdown_row(output_headers) + newline)
            current_header = header
            expect_separator = True
            table_count += 1
            continue

        if current_header and expect_separator:
            if not is_separator_row(cells, current_header.source_column_count):
                raise ValueError("Project table header is not followed by a valid separator row")
            text_alignment = ":---" if current_header.compact else "---"
            output.append(
                render_markdown_row([text_alignment] * (len(output_headers) - 1) + [":---:"])
                + newline
            )
            expect_separator = False
            continue

        if current_header:
            if not cells:
                current_header = None
            else:
                locale = current_header.locale
                base_count = 2 if current_header.compact else len(locale.base_headers)
                repository = parse_github_repository(cells[0] if current_header.compact else line)
                if repository:
                    if len(cells) not in (
                        base_count,
                        current_header.source_column_count,
                    ):
                        raise ValueError(f"Unexpected project table row: {line}")
                    metadata = metadata_by_repository.get(repository)
                    base_cells = list(cells[:base_count])

                    if (
                        metadata
                        and metadata.status is RepositoryStatus.MOVED
                        and metadata.new_full_name
                    ):
                        base_cells = [
                            replace_repository_url(c, repository, metadata.new_full_name)
                            for c in base_cells
                        ]

                    previous = cells[base_count:]
                    if current_header.compact:
                        managed_cells = compact_metadata_cells(metadata, locale, previous)
                    elif metadata and metadata.status in (
                        RepositoryStatus.ARCHIVED,
                        RepositoryStatus.REMOVED,
                    ):
                        managed_cells = deprecated_cells(metadata, locale)
                    elif metadata:
                        previous_release = previous[2] if previous else None
                        managed_cells = metadata_cells(
                            metadata, today, locale, previous_release
                        )
                    elif previous:
                        # Transient fetch failure (rate limit / network / 5xx):
                        # keep the last good values but flag with a warning prefix
                        # so it does not read as fresh data. Skip the prefix if the
                        # previous run already added one, otherwise repeated runs
                        # accumulate "⚠️ ⚠️ ..." prefixes.
                        previous[0] = mark_fetch_failure(previous[0])
                        if len(previous) == len(locale.legacy_metadata_headers):
                            previous.append(locale.fetch_failed)
                        managed_cells = tuple(previous)
                    else:
                        managed_cells = (
                            "⚠️ " + locale.fetch_failed,
                            *((locale.fetch_failed,) * (len(locale.metadata_headers) - 1)),
                        )
                    stars = managed_cells[-1]
                    if stars.isascii() and stars.isdecimal():
                        managed_cells = (*managed_cells[:-1], format_stars(int(stars)))
                    output.append(
                        render_markdown_row([*base_cells, *managed_cells]) + newline
                    )
                    repository_count += 1
                    continue

        output.append(original_line)

    if expect_separator:
        # The file ended right after a header with no separator row.
        raise ValueError("Project table header is not followed by a valid separator row")

    return "".join(output), table_count, repository_count


def repositories_in_managed_tables(content: str) -> list[tuple[str, str]]:
    repositories: list[tuple[str, str]] = []
    current_header: ManagedTableHeader | None = None

    for line in content.splitlines():
        cells = parse_markdown_row(line)
        header = parse_managed_table_header(cells) if cells else None
        if header:
            current_header = header
            continue
        if not cells:
            current_header = None
        elif current_header:
            repository = parse_github_repository(cells[0] if current_header.compact else line)
            if repository and repository not in repositories:
                repositories.append(repository)

    return repositories


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--readme",
        dest="readmes",
        action="append",
        type=Path,
        help="README to update; repeat for multiple files (defaults to README.md and README_EN.md)",
    )
    parser.add_argument("--api-base", default="https://api.github.com")
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    return parser.parse_args()


def _sanitize_summary_text(value: str) -> str:
    """Collapse newlines and replace backticks so a message survives being
    wrapped in a Markdown inline-code span (backslash escapes do not work
    inside code spans, so backticks are replaced with single quotes)."""
    return value.replace("\r", " ").replace("\n", " ").replace("`", "'")


def write_step_summary(
    *,
    moved_repos: list[tuple[str, str]],
    failures: list[str],
    release_failed_repos: list[tuple[str, str]],
    deprecated_repos: list[tuple[tuple[str, str], "RepositoryMetadata"]],
) -> None:
    """Append a structured run summary to GITHUB_STEP_SUMMARY.

    No-op when nothing happened or no summary path is configured. Write errors
    are surfaced as a warning and never raise — the README update result must
    not depend on summary writability.
    """
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
    if not (moved_repos or failures or release_failed_repos or deprecated_repos):
        return

    sections: list[str] = ["### README repository metadata update", ""]
    if failures:
        sections.append("#### Repository fetch failures")
        for failure in failures:
            slug, _, message = failure.partition(": ")
            sections.append(
                f"- `{_sanitize_summary_text(slug)}` — `{_sanitize_summary_text(message)}`"
            )
        sections.append("")
    if release_failed_repos:
        sections.append("#### Release fetch failures")
        for owner, repo in release_failed_repos:
            sections.append(f"- `{owner}/{repo}` — previous release kept if present")
        sections.append("")
    if moved_repos:
        sections.append("#### Moved repositories")
        for owner, repo in moved_repos:
            sections.append(f"- `{owner}/{repo}` — repository URL rewritten")
        sections.append("")
    if deprecated_repos:
        sections.append("#### Archived or inaccessible repositories")
        for (owner, repo), metadata in deprecated_repos:
            label = (
                "archived"
                if metadata.status is RepositoryStatus.ARCHIVED
                else "not publicly accessible (HTTP 404)"
            )
            sections.append(f"- `{owner}/{repo}` — {label}")
        sections.append("")

    try:
        with Path(summary_path).open("a", encoding="utf-8") as summary:
            summary.write("\n".join(sections) + "\n")
    except OSError as error:
        print(f"Warning: could not write step summary: {error}", file=sys.stderr)


def main() -> int:
    args = parse_args()
    root = Path(__file__).resolve().parents[1]
    readmes = args.readmes or [root / "README.md", root / "README_EN.md"]
    contents = {readme: readme.read_text(encoding="utf-8") for readme in readmes}
    repositories: list[tuple[str, str]] = []
    for content in contents.values():
        for repository in repositories_in_managed_tables(content):
            if repository not in repositories:
                repositories.append(repository)
    if not repositories:
        print("No GitHub repositories found in managed project tables", file=sys.stderr)
        return 1

    token = os.environ.get("GITHUB_TOKEN")
    metadata_by_repository: dict[tuple[str, str], RepositoryMetadata] = {}
    failures: list[str] = []
    with ThreadPoolExecutor(max_workers=min(4, len(repositories))) as executor:
        future_to_repository = {
            executor.submit(
                fetch_repository_metadata,
                owner,
                repo,
                token=token,
                api_base=args.api_base.rstrip("/"),
            ): (owner, repo)
            for owner, repo in repositories
        }
        for future in as_completed(future_to_repository):
            owner, repo = future_to_repository[future]
            try:
                metadata_by_repository[(owner, repo)] = future.result()
                print(f"Fetched {owner}/{repo}", flush=True)
            except Exception as error:
                failures.append(f"{owner}/{repo}: {error}")
                print(f"Warning: {failures[-1]}", file=sys.stderr, flush=True)

    # Generate every README before writing any of them, so a validation
    # failure in one file cannot leave another already written to disk.
    pending_updates: dict[Path, tuple[str, int, int]] = {}
    total_table_count = 0
    total_repository_count = 0
    for readme, content in contents.items():
        updated, table_count, repository_count = update_readme(
            content,
            metadata_by_repository,
            today=args.today,
        )
        pending_updates[readme] = (updated, table_count, repository_count)
        total_table_count += table_count
        total_repository_count += repository_count

    for readme, (updated, table_count, repository_count) in pending_updates.items():
        readme.write_text(updated, encoding="utf-8")
        print(f"Updated {readme}: {repository_count} rows across {table_count} tables")

    print(
        f"Updated {total_repository_count} rows across {total_table_count} tables "
        f"in {len(readmes)} README files"
    )

    moved_repos = [
        slug
        for slug, metadata in metadata_by_repository.items()
        if metadata.status is RepositoryStatus.MOVED
    ]
    deprecated_repos = [
        (slug, metadata)
        for slug, metadata in metadata_by_repository.items()
        if metadata.status in (RepositoryStatus.ARCHIVED, RepositoryStatus.REMOVED)
    ]
    release_failed_repos = [
        slug
        for slug, metadata in metadata_by_repository.items()
        if metadata.release_fetch_failed
    ]

    # Always return 0: status markers must be written AND committed so
    # reviewers see them in the README. Surfacing happens via stderr + the
    # GitHub Actions step summary, not via a failing exit code (which would
    # skip the commit step in the workflow).
    if moved_repos:
        print("Rewrote transferred repository link(s):", file=sys.stderr)
        for owner, repo in moved_repos:
            print(f"  - {owner}/{repo}", file=sys.stderr)

    if failures:
        print(
            f"Completed with {len(failures)} transient fetch failure(s):",
            file=sys.stderr,
        )
        for failure in failures:
            print(f"  - {failure}", file=sys.stderr)

    if release_failed_repos:
        print(
            f"{len(release_failed_repos)} repository(ies) had transient release "
            "fetch failures; previous release values retained:",
            file=sys.stderr,
        )
        for owner, repo in release_failed_repos:
            print(f"  - {owner}/{repo}", file=sys.stderr)

    if deprecated_repos:
        print(
            f"Flagged {len(deprecated_repos)} archived or inaccessible repository(ies); "
            "markers written to README, please review:",
            file=sys.stderr,
        )
        for (owner, repo), metadata in deprecated_repos:
            label = (
                "archived"
                if metadata.status is RepositoryStatus.ARCHIVED
                else "not publicly accessible (HTTP 404)"
            )
            print(f"  - {owner}/{repo} ({label})", file=sys.stderr)

    write_step_summary(
        moved_repos=moved_repos,
        failures=failures,
        release_failed_repos=release_failed_repos,
        deprecated_repos=deprecated_repos,
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
