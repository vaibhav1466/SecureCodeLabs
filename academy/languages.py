"""Registry shared by series, coverage and discovery.

Reserve distinct route components for planned languages. A reserved slug alone
does not expose a language, course or coverage row to learners.
"""

SUPPORTED = ("Python", "JavaScript", "TypeScript", "Java", "PHP", "C#", "Go")
ROUTES = {
    "C#": "csharp",
    "Rust": "rust",
    "C": "c",
    "C++": "cpp",
    "Kotlin": "kotlin",
    "Swift": "swift",
    "Ruby": "ruby",
    "Dart": "dart",
}
