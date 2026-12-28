import pyfiglet
from rich.console import Console
from rich.table import Table
import os


sem3={
  # [credit, marks obtd, grade, grade point, points earned]
  "PTC" : [4, 0, "", 0, 0],
  "PTC_Prac" : [2, 0, "", 0, 0],
  "Bioethics&IPR" : [4, 0, "", 0, 0],
  "Nutrition" : [3, 0, "", 0, 0],
  "ACC" : [2, 0, "", 0, 0],
  "ACC_Prac" : [1, 0, "", 0, 0],
  "SGPA" : 0,
  "CGPA_old" : 0,
  "CGPA_new" : 0,
  }

sem2={
  # [credit, marks obtd, grade, grade point, points earned]
  "Eng" : [2, 0, "", 0, 0],
  "Cell_Mol" : [4, 0, "", 0, 0],
  "Cell_Mol_Prac" : [2, 0, "", 0, 0],
  "DBDM" : [3, 0, "", 0, 0],
  "Mol_diag" : [4, 0, "", 0, 0],
  "Bioana_Tools" : [3, 0, "", 0, 0],
  "Digi&Tech" : [2, 0, "", 0, 0],
  "Health" : [2, 0, "", 0, 0],
  "SGPA" : 0,
  "CGPA_old" : 0,
  "CGPA_new" : 0,
  }



### CHANGE THESE NUMBERS WITH EACH SEMESTER : ####
# ---> just add new sem's total credit count :
all_sem_total_credits = {
  1 : 20,
  2 : 22,
  3 : 16,
  4 : 0,
  5 : 0,
  6 : 0,
  7 : 0,
  8 : 0
  }

# ---> specify Current sem ! :
current_sem = sem3
sem_num = 3

cumu_credits_before_current_sem = 0
for i, value in all_sem_total_credits.items() :
  if i <= sem_num-1 :
    cumu_credits_before_current_sem += value


cumu_credits_after_current_sem = sum(all_sem_total_credits.values())

### ##############################################

ascii_text = pyfiglet.figlet_format(f"SEM {sem_num}\nRESULTS", font="block")

#
# ok, this is the pseudo code :
#
# CGPA3= (current_sem["CGPA_old"]*cumu_credits_before_current_sem) + (sum(current_sem.AllValueThatIsAList[0])) * current_sem.AllValueThatIsAList[3])/cumu_credits_after_current_sem





def get_info(current_sem):
  for i, value in current_sem.items():
    if isinstance(value, list):
      current_sem[i][1] = float(input(f"Marks Obtained in {i} : "))
  current_sem["CGPA_old"] = float(input("Your CGPA before this sem: "))
  os.system("clear")




def produce_data(current_sem):
  total_points_earned = 0
  total_credits = 0

  for i, value in current_sem.items():
    if isinstance(value, list):

      max_marks = 0
      if value[0] == 4 : max_marks = 100
      elif value[0] == 3 : max_marks = 75
      elif value[0] == 2 : max_marks = 50
      elif value[0] == 1 : max_marks = 25
      percentage = (value[1] / max_marks) * 100


      if 90 <= percentage <= 100:
        value[2] = "O"
        value[3] = 10
        value[4] = int(value[0] * value[3])

      elif 80 <= percentage <= 89:
        value[2] = "A+"
        value[3] = 9
        value[4] = int(value[0] * value[3])

      elif 70 <= percentage <= 79:
        value[2] = "A"
        value[3] = 8
        value[4] = int(value[0] * value[3])

      elif 65 <= percentage <= 69:
        value[2] = "B+"
        value[3] = 7
        value[4] = int(value[0] * value[3])

      elif 55 <= percentage <= 64:
        value[2] = "B"
        value[3] = 6
        value[4] = int(value[0] * value[3])

      elif 50 <= percentage <= 54:
        value[2] = "C"
        value[3] = 5
        value[4] = int(value[0] * value[3])

      elif 0 <= value[1] <= 49:
        value[2] = "F"
        value[3] = 0
        value[4] = int(value[0] * value[3])

      total_points_earned += value[4]
      total_credits += value[0]


  current_sem["SGPA"] = total_points_earned / total_credits
  current_sem["CGPA_new"] = (
    (current_sem["CGPA_old"] * cumu_credits_before_current_sem)
    + sum(
        value[0] * value[3]
        for value in current_sem.values()
        if isinstance(value, list)
      )
    ) / cumu_credits_after_current_sem


def print_info(current_sem):
  produce_data(current_sem)
  print(ascii_text)

  console = Console()

  grade_table = Table(title=f"Semester {sem_num} Results")

  grade_table.add_column("Subject", style="cyan")
  grade_table.add_column("Credits", justify="center")
  grade_table.add_column("Marks", justify="center")
  grade_table.add_column("Grade", justify="center")
  grade_table.add_column("Grade Point", justify="center")
  grade_table.add_column("Points Earned", justify="center")

  for subject, data in current_sem.items():
    if isinstance(data, list):
      credits, marks, grade, grade_pt, pts_ernd = data
      grade_table.add_row(subject, str(credits), str(marks), str(grade), str(grade_pt), str(pts_ernd))


  SGPA_CGPA_table = Table(title="Semester Summary")

  SGPA_CGPA_table.add_column("Grade Point Average", style="bold cyan")
  SGPA_CGPA_table.add_column("Value", justify="center")
  SGPA_CGPA_table.add_row("SGPA", str(round(current_sem["SGPA"], 2)))
  SGPA_CGPA_table.add_row("New CGPA", str(round(current_sem["CGPA_new"], 2)))



## Printing Tables
  console.print(grade_table)
  console.print(SGPA_CGPA_table)




get_info(current_sem)
print_info(current_sem)

