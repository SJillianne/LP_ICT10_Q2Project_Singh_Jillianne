
from pyscript import display, document
# Skills Test - 2nd Quarter

# Candidate Checker
def candidate_checker(e):
    club_members = {
        'anthea alavado','jillianne singh','jade saquido','ninah lim','cai torrejon','yijin jeong','sims sanchez','gabbi ibarra','aria bonsol','lexi joaquin'
    }
    f_name = document.getElementById('first_name').value
    l_name = document.getElementById('last_name').value
    candidate = f_name + ' ' + l_name
    member_checker = candidate.lower() in club_members
    messages = (
        f'Sorry {candidate}, your name is not on the list.',
        f'Congratulations {candidate}!\nYou are now part of the Luminara Dance club.'
    ) # 0 and 1, True or False

    document.getElementById('result').innerHTML = messages[member_checker]

#kuminara members
def result_checker(e):
    document.getElementById('output').innerHTML = " "
    grade7 = {'aria bonsol', 'cai torrejon', 'yijin jeong'}
    grade8 = {'gabbi ibarra', 'lexi joaquin'}
    grade9 = {'jillianne singh', 'jade saquido', 'ninah lim'}
    grade10 = {'anthea alavado'}
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value
    new_members = first_name + " " + last_name
    new_members_set = {new_members}
    all_members = grade7 | grade8 | grade9 | grade10 | new_members_set
    total_members = len(grade7 | grade8 | grade9 | grade10 | new_members_set)
    members_list = "<br>".join(sorted(all_members))
    document.getElementById('output').innerHTML = f'All members:<br> {members_list}'
    display(f'Total members: {total_members}', target='output')

# Element Checker
def element_checker(e):
    document.getElementById('result').innerHTML = " "

    element1 = document.getElementById('element_name').value.strip().title()

    # Using .get() - no if statement
    result = non_metals.get(
        element1,
        ("Element not found", "-", "-")
    )

    document.getElementById('result').innerHTML = f"""
    <b>Symbol:</b> {element1}<br>
    <b>Element:</b> {result[0]}<br>
    <b>Atomic Number:</b> {result[1]}<br>
    <b>Atomic Mass:</b> {result[2]}
    """


# nonmetal elments
non_metals = {
     'H': ('Hydrogen', 1, 1.008),
    'C': ('Carbon', 6, 12.011),
    'N': ('Nitrogen', 7, 14.007),
    'O': ('Oxygen', 8, 15.999),
    'P': ('Phosphorus', 15, 30.974),
    'S': ('Sulfur', 16, 32.06),
    'Se': ('Selenium', 34, 78.971),
    'F': ('Fluorine', 9, 18.998),
    'Cl': ('Chlorine', 17, 35.45),
    'Br': ('Bromine', 35, 79.904),
    'I': ('Iodine', 53, 126.904),
    'He': ('Helium', 2, 4.0026),
    'Ne': ('Neon', 10, 20.180),
    'Ar': ('Argon', 18, 39.948),
    'Kr': ('Krypton', 36, 83.798),
    'Xe': ('Xenon', 54, 131.293),
    'Rn': ('Radon', 86, 222)
} soooo hiraaaappppp
