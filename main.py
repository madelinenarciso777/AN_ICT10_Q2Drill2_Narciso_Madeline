from pyscript import document

grade_7 = {"Alice Blue", "Anita Bath"}
grade_8 = {"Billy Sparks", "Eileen Dover"}
grade_9 = {"Ella Vator", "Francisco Portero", "Joe Kerr"}
grade_10 = {"Juanito Lakarin", "Justin Case", "Ligaya Anonuevo"}

added_members = set()

def render_members(master_set):
    output = document.getElementById("output")
    formatted_members = "<br>".join(sorted(master_set))
    output.innerHTML = (
        f"<p class='mb-2'><strong>All members:</strong><br>{formatted_members}</p>"
        f"<p class='mb-0'><strong>Total members:</strong> {len(master_set)}</p>"
    )

def add_member(event):
    global added_members

    first = document.getElementById("first_name").value.strip()
    last = document.getElementById("last_name").value.strip()
    full_name = f"{first} {last}".strip()

    added_members = added_members | {full_name}
    master_members = grade_7 | grade_8 | grade_9 | grade_10 | added_members

    document.getElementById("first_name").value = ""
    document.getElementById("last_name").value = ""

    render_members(master_members)

initial_master = grade_7 | grade_8 | grade_9 | grade_10 | added_members
render_members(initial_master)
