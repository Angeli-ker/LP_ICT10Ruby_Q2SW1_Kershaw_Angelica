from pyscript import document

# List of ICT Club members
club_members = [
    "John Doe",
    "Maria Santos",
    "Alex Cruz",
    "Jane Smith",
    "Juan Dela Cruz"
]

def verify_candidate(event):

  
    first_name = document.querySelector("#first-name").value.strip()
    last_name = document.querySelector("#last-name").value.strip()

    # Check if both fields are filled
    result = document.querySelector("#result")

    if not first_name or not last_name:
        result.innerText = "Please enter your first and last name."
        return

    # Combine first and last name
    full_name = first_name + " " + last_name

    # Check membership (ignores capitalization)
    is_member = full_name.casefold() in [
        name.casefold() for name in club_members
    ]

    # Display the result
    messages = {
        True: f"Congratulations {full_name}! You are now part of the ICT club.",
        False: f"Sorry {full_name}, your name is not on the list."
    }

    result.innerText = messages[is_member]


# Connect the button to the function
document.querySelector("#enter-btn").addEventListener(
    "click", verify_candidate
)
