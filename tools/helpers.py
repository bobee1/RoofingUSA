"""Small HTML helpers for content files."""
T = lambda rows, head: ('<div class="table-wrap"><table><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>" +
                        "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
UL = lambda items: '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
OL = lambda items: '<ol class="steps">' + "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in items) + "</ol>"
FIG = lambda name, alt, cap: f'<figure class="inline-fig">{{IMG:{name}|{alt}}}<figcaption>{cap}</figcaption></figure>'

