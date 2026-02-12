from pathlib import Path

def normalize_artifact_path(path: str) -> str:
    """
    Convert absolute / OS-specific paths to artifact-relative paths.
    """
    p = Path(path)

    if "frames" in p.parts:
        idx = p.parts.index("frames")
        return "/".join(p.parts[idx:])

    return p.name