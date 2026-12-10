import sublime, sublime_plugin, os, subprocess, shutil, re
from datetime import date


class CreateMoodleUsers(sublime_plugin.TextCommand):
    def run(self, edit):
        extractusers(self, edit)
        # savefile(self, edit)

def extractusers(self, edit):
    csvstring = "username,auth,firstname,lastname,email,profile_field_position,profile_field_employment,profile_field_contract,profile_field_department,cohort1\n"
    self.view.sel().clear()  # clear any existing selections
    fullnames = []
    firstnames = []
    lastnames = []
    emails = []
    usernames = []
    positions = []
    departments = []
    employments = []
    contracts = []

    # find all full names.  Extract first and last names
    for rgn in self.view.find_all('(?<=Name:\n)(.*)'):
        fullname = self.view.substr(rgn)
        fullnames.append(fullname)
        nameparts = fullname.split(" ")
        firstnames.append(nameparts[0])
        lastnames.append(" ".join(nameparts[1:]))

    # find all emails and usernames
    for rgn in self.view.find_all('(?<=TAFE Gippsland Email Address:\n)(.*)'):
        email = self.view.substr(rgn)
        emails.append(email)
        emailparts = email.split("@")
        usernames.append(emailparts[0])

    # find all Position Titles:
    for rgn in self.view.find_all('(?<=Position Title:\n)(.*)'):
        position = self.view.substr(rgn).replace('&','and')
        positions.append(position)

    # find all Department:
    for rgn in self.view.find_all('(?<=Department:\n)(.*)'):
        department = self.view.substr(rgn).replace('&','and')
        departments.append(department)

    # find all Employment Status:
    for rgn in self.view.find_all('(?<=Employment Status:\n)(.*)'):
        employment = self.view.substr(rgn).replace('&','and')
        employments.append(employment)

    # find all Contract Type::
    for rgn in self.view.find_all('(?<=Contract Type:\n)(.*)'):
        contract = self.view.substr(rgn).replace('&','and')
        contracts.append(contract)

    for idx, val in enumerate(usernames):
        # "username,auth,firstname,lastname,email,profile_field_position,profile_field_employment,profile_field_contract,department,cohort1"
        csvstring += f"{usernames[idx].lower()},saml2,{firstnames[idx]},{lastnames[idx]},{emails[idx]},{positions[idx]},{employments[idx]},{contracts[idx]},{departments[idx]},all\n"

    # Replace current document with resulting CSV
    today = date.today()
    print("Today's date:", today)


    self.view.run_command("select_all")
    sels = self.view.sel()
    for sel in sels:
        self.view.replace(edit, sel, csvstring)
    self.view.sel().clear()

# def savefile(self, edit):
#     file_name = self.view.file_name()
#     dir_name = os.path.dirname(file_name)
#     base_name = os.path.basename(file_name)
#     base_base, base_ext = os.path.splitext(base_name)
#     target_dir = dir_name
#     target_file = base_base+"_GIFT"+base_ext
#     target_target = os.path.join(target_dir, target_file)

