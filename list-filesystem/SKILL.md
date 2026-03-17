---
name: list-filesystem
description: List files and directories with their last modified timestamps. Use when the user asks to "list the filesystem", "show files", "what files exist", "list all files and when they were last modified", or any variation of browsing/exploring directory contents with modification times.
---

# List Filesystem

List files and directories with last-modified timestamps.

## Default behavior

find <path> -not -path '*/.git/*' | sort | xargs ls -ld --time-style='+%Y-%m-%d %H:%M:%S' 2>/dev/null

Default path: `/root/.openclaw/workspace`

## Options

- **Specific directory**: Use the path the user provides
- **Max depth**: Add `-maxdepth N` to limit nesting (default: unlimited)
- **Files only**: Add `-type f`
- **Dirs only**: Add `-type d`

## Output format

Present results as a clean list, grouping by directory if large. Show file/directory name (relative path) + last modified date and time.
