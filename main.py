from pyscript import display, document

def get_info(e):
    document.getElementById('output').innerHTML = " "
    info1 = document.getElementById('name').value
    info2 = document.getElementById('age').value
    info3 = document.getElementById('school').value

    info = f"""
        📍 Student Information: 
        Name: {info1}
        Age: {info2}
        School: {info3} \n
        📚 About the student: 
        {info1} is a {info2} year old that studies at {info3}.
        Charlize Galang created this code through \"PyScript\".
        """

    display(info, target="output")


    