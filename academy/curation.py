"""Editorial plans and optional sequences. Neither creates a new lab or certificate."""

SPECIALIZATIONS = [
    (
        "Tenant data access",
        "Apply identity, membership and projection requirements from a single policy to a multi-file export.",
        ("collection-policy", "orm-projection", "team-join", "reading-room"),
    ),
    (
        "Financial reporting",
        "Connect exact amounts to transaction guarantees and an auditable release decision.",
        ("invoice-rounding", "atomic-catalog", "region-summary", "settlement-pack"),
    ),
    (
        "Privacy engineering",
        "Account for response fields, ownership and the limits of aggregate disclosure.",
        ("project-export", "public-card", "reading-journal", "dispatch-summary"),
    ),
]


def specializations(labs):
    for name, objective, ids in SPECIALIZATIONS:
        if all(k in labs for k in ids):
            items = [labs[k] for k in ids]
            for b in items:
                b["paths"] = b.get("paths", "") + " " + name
            yield dict(
                name=name,
                objective=objective,
                steps=items,
                done=sum(b["done"] for b in items),
            )
