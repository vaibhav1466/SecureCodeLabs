"""Course display copy. Paths remain the sole source of curriculum membership."""

COPY = {
    "Foundations": (
        "Follow a value from collection to display, export and cleanup.",
        "Basic control flow",
    ),
    "Python": (
        "Practice small contracts for data, files and financial records.",
        "Python functions and lists",
    ),
    "JavaScript and TypeScript": (
        "Protect browser output and narrow the data crossing typed interfaces.",
        "JavaScript objects and promises",
    ),
    "Java": (
        "Check ownership of mutable state and reason about time boundaries.",
        "Classes and constructors",
    ),
    "PHP": (
        "Review JSON output and agree on an explicit CSV contract.",
        "PHP arrays and streams",
    ),
    "Applied controls": (
        "Verify controls in services, database calls and review reports.",
        "Foundations or equivalent",
    ),
    "Python database security": (
        "Move from single-value lookups to scoped reporting with SQLite, Django and SQLAlchemy.",
        "Python functions and basic SQL",
    ),
    "JavaScript database security": (
        "Check SQLite worker queries, large integers and competing job claims.",
        "JavaScript functions and SQL SELECT",
    ),
    "TypeScript database security": (
        "Narrow unknown values and preserve domain guarantees across typed repositories.",
        "TypeScript unions and SQL SELECT",
    ),
    "Java database security": (
        "Trace JDBC bindings, cursor ownership and exact numeric writes.",
        "Java methods and basic SQL",
    ),
    "PHP database security": (
        "Review PDO binding time, fetch modes and export cleanup.",
        "PHP arrays and SQL SELECT",
    ),
    "C# database security": (
        "Use EF Core projections, membership checks and revision-aware writes.",
        "C# lambdas and basic SQL",
    ),
    "Go database security": (
        "Follow context cancellation, cursor failures and memory ownership in database/sql.",
        "Go functions and error returns",
    ),
    "JavaScript input validation": (
        "Validate Express forms, request budgets and canonical handles.",
        "JavaScript objects and request handlers",
    ),
    "JavaScript output encoding": (
        "Follow text from the DOM to Vue, React and structured Next.js data.",
        "Browser DOM basics",
    ),
    "TypeScript input validation": (
        "Narrow unknown input and enforce DTO contracts with NestJS.",
        "TypeScript functions and types",
    ),
    "TypeScript output encoding": (
        "Review Angular templates, typed DOM operations and Next.js server data.",
        "TypeScript and HTML",
    ),
    "Java input validation": (
        "Combine Jakarta constraints, strict dates and Spring MVC collection validation.",
        "Java classes and strings",
    ),
    "Java output encoding": (
        "Choose representations for JSP, form queries, XML and Jakarta JSON.",
        "Java strings and HTTP responses",
    ),
    "PHP input validation": (
        "Check structured forms and canonical dates in PHP, Symfony and Laravel.",
        "PHP arrays and scalar types",
    ),
    "PHP output encoding": (
        "Move text safely through HTML, Blade, Twig and query strings.",
        "PHP strings and HTML",
    ),
    "C# input validation": (
        "Handle missing data, decimal formats and interval rules in .NET.",
        "C# methods and nullable values",
    ),
    "C# output encoding": (
        "Review text, HTML fragments and dynamic links in Razor and Blazor.",
        "C# strings and HTML",
    ),
    "Go input validation": (
        "Separate input sources, validate JSON streams and bind Gin routes.",
        "Go error returns and HTTP",
    ),
    "Go output encoding": (
        "Trace contextual template encoding and recover from rendering failures.",
        "Go functions and writers",
    ),
}


def enrich_courses(courses):
    from .discovery import stats

    for course in courses:
        steps = course["steps"]
        info = stats(steps)
        unfinished = [b for b in steps if b["last_attempt"] and not b["done"]]
        if unfinished:
            info["start"] = max(unfinished, key=lambda b: b["last_attempt"])
        description, prerequisites = COPY.get(
            course["name"],
            (steps[0]["concept"], steps[0].get("prerequisites", "Basic programming")),
        )
        course.update(
            info,
            description=description,
            prerequisites=prerequisites,
            modules=len({b["group"] for b in steps})
            if len({b["subject"] for b in steps}) == 1
            else len({b["subject"] for b in steps}),
            languages={b["lang"]: b["language"] for b in steps},
        )
