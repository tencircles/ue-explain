#!/usr/bin/env python3
"""Parse UE5 headers and generate markdown reference entries."""

import re
import os
import sys
from pathlib import Path
from dataclasses import dataclass, field


@dataclass
class UProperty:
    name: str
    type: str
    specifiers: str
    comment: str


@dataclass
class UFunction:
    name: str
    return_type: str
    params: str
    specifiers: str
    comment: str


@dataclass
class UClass:
    name: str
    parent: str
    specifiers: str
    comment: str
    source_file: str
    module: str
    properties: list = field(default_factory=list)
    functions: list = field(default_factory=list)


def extract_comment_above(lines: list[str], idx: int) -> str:
    """Extract the comment block immediately above line idx."""
    comments = []
    i = idx - 1
    while i >= 0:
        line = lines[i].strip()
        if line.startswith("//"):
            comments.insert(0, line.lstrip("/").strip())
            i -= 1
        elif line.startswith("*") or line.startswith("/**") or line.startswith("*/"):
            text = line.lstrip("*/ ").rstrip("*/ ")
            if text:
                comments.insert(0, text)
            i -= 1
        elif line == "":
            break
        else:
            break
    return " ".join(comments).strip()


def parse_header(filepath: Path, module: str) -> list[UClass]:
    """Parse a single header file for UCLASS/UPROPERTY/UFUNCTION."""
    try:
        content = filepath.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return []

    lines = content.splitlines()
    classes = []
    current_class = None

    for i, line in enumerate(lines):
        stripped = line.strip()

        # Match UCLASS
        uclass_match = re.match(r'UCLASS\(([^)]*)\)', stripped)
        if uclass_match:
            specifiers = uclass_match.group(1)
            # Next non-empty line should have class declaration
            for j in range(i + 1, min(i + 5, len(lines))):
                cls_match = re.match(
                    r'class\s+(?:\w+_API\s+)?(\w+)\s*(?::\s*public\s+(\w+))?',
                    lines[j].strip()
                )
                if cls_match:
                    comment = extract_comment_above(lines, i)
                    current_class = UClass(
                        name=cls_match.group(1),
                        parent=cls_match.group(2) or "",
                        specifiers=specifiers,
                        comment=comment,
                        source_file=filepath.name,
                        module=module,
                    )
                    classes.append(current_class)
                    break

        # Match UPROPERTY
        if current_class and stripped.startswith("UPROPERTY("):
            prop_match = re.match(r'UPROPERTY\(([^)]*)\)', stripped)
            if prop_match:
                specifiers = prop_match.group(1)
                comment = extract_comment_above(lines, i)
                # Next line has the type + name
                if i + 1 < len(lines):
                    decl = lines[i + 1].strip().rstrip(";").strip()
                    # Parse "Type Name" or "Type Name = default"
                    parts = decl.split("=")[0].strip().rsplit(None, 1)
                    if len(parts) == 2:
                        current_class.properties.append(UProperty(
                            name=parts[1],
                            type=parts[0],
                            specifiers=specifiers,
                            comment=comment,
                        ))

        # Match UFUNCTION
        if current_class and stripped.startswith("UFUNCTION("):
            func_match = re.match(r'UFUNCTION\(([^)]*)\)', stripped)
            if func_match:
                specifiers = func_match.group(1)
                comment = extract_comment_above(lines, i)
                # Find the function signature (may be on next line or line after)
                for j in range(i + 1, min(i + 4, len(lines))):
                    fn_match = re.match(
                        r'\s*(?:virtual\s+)?(?:static\s+)?(\S+)\s+(\w+)\s*\(([^)]*)\)',
                        lines[j]
                    )
                    if fn_match:
                        current_class.functions.append(UFunction(
                            name=fn_match.group(2),
                            return_type=fn_match.group(1),
                            params=fn_match.group(3).strip(),
                            specifiers=specifiers,
                            comment=comment,
                        ))
                        break

    return classes


def class_to_markdown(cls: UClass) -> str:
    """Generate a markdown entry for a UClass."""
    lines = [
        f"# {cls.name}",
        "",
    ]

    if cls.comment:
        lines.append(cls.comment)
        lines.append("")

    lines.append(f"**Parent:** `{cls.parent}`" if cls.parent else "**Parent:** none")
    lines.append(f"**Module:** {cls.module}")
    lines.append(f"**Header:** `{cls.source_file}`")

    if cls.specifiers:
        lines.append(f"**Specifiers:** `{cls.specifiers}`")

    lines.append("")

    # Properties
    bp_props = [p for p in cls.properties if "BlueprintReadWrite" in p.specifiers or "BlueprintReadOnly" in p.specifiers]
    if bp_props:
        lines.append("## Properties")
        lines.append("")
        lines.append("| Name | Type | Access | Description |")
        lines.append("|------|------|--------|-------------|")
        for p in bp_props[:30]:  # cap to avoid huge tables
            access = "ReadWrite" if "ReadWrite" in p.specifiers else "ReadOnly"
            desc = p.comment[:80] if p.comment else ""
            lines.append(f"| `{p.name}` | `{p.type}` | {access} | {desc} |")
        if len(bp_props) > 30:
            lines.append(f"| ... | | | +{len(bp_props) - 30} more |")
        lines.append("")

    # Functions
    bp_funcs = [f for f in cls.functions if "BlueprintCallable" in f.specifiers or "BlueprintImplementableEvent" in f.specifiers or "BlueprintPure" in f.specifiers]
    if bp_funcs:
        lines.append("## Functions")
        lines.append("")
        for f in bp_funcs[:30]:
            kind = ""
            if "BlueprintImplementableEvent" in f.specifiers:
                kind = " (event)"
            elif "BlueprintPure" in f.specifiers:
                kind = " (pure)"
            lines.append(f"### `{f.name}`{kind}")
            if f.comment:
                lines.append(f.comment)
            sig = f"`{f.return_type} {f.name}({f.params})`"
            lines.append(f"```cpp\n{f.return_type} {f.name}({f.params})\n```")
            lines.append("")
        lines.append("")

    return "\n".join(lines)


def main():
    headers_dir = Path(__file__).parent / "headers"
    docs_dir = Path(__file__).parent / "docs"
    docs_dir.mkdir(exist_ok=True)

    all_classes = []

    for module_dir in sorted(headers_dir.iterdir()):
        if not module_dir.is_dir():
            continue
        module_name = module_dir.name
        for header in sorted(module_dir.glob("*.h")):
            classes = parse_header(header, module_name)
            all_classes.extend(classes)

    # Filter to classes with at least some BP-visible API
    useful = [c for c in all_classes if c.properties or c.functions]

    print(f"Parsed {len(all_classes)} classes, {len(useful)} with BP-visible API")

    # Generate individual markdown files
    for cls in useful:
        md = class_to_markdown(cls)
        safe_name = cls.name.replace("<", "").replace(">", "")
        (docs_dir / f"{safe_name}.md").write_text(md, encoding="utf-8")

    # Generate index
    index_lines = [
        "# UE5 Class Reference",
        "",
        f"Auto-generated from UE 5.5 source headers. {len(useful)} classes with Blueprint-visible API.",
        "",
        "## Classes by Module",
        "",
    ]

    by_module = {}
    for cls in useful:
        by_module.setdefault(cls.module, []).append(cls)

    for module in sorted(by_module.keys()):
        classes = sorted(by_module[module], key=lambda c: c.name)
        index_lines.append(f"### {module} ({len(classes)})")
        for cls in classes:
            prop_count = len([p for p in cls.properties if "Blueprint" in p.specifiers])
            func_count = len([f for f in cls.functions if "Blueprint" in f.specifiers])
            desc = cls.comment[:60] + "..." if len(cls.comment) > 60 else cls.comment
            index_lines.append(f"- [{cls.name}](docs/{cls.name}.md) -- {desc or 'no description'} ({prop_count}P {func_count}F)")
        index_lines.append("")

    (Path(__file__).parent / "INDEX.md").write_text("\n".join(index_lines), encoding="utf-8")
    print(f"Generated {len(useful)} docs + index")


if __name__ == "__main__":
    main()
