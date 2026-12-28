import pyfiglet
from rich.console import Console
from rich.table import Table
import os
import streamlit as st
import base64
from pathlib import Path



st.markdown("""
<style>
/* ########## Input field */

.stNumberInput input {
  font-size: 20px !important;
  height: 50px !important;
}

/* ########## Input labels */

div[data-testid="stNumberInput"] label p {
  font-size: 20px !important;
  font-weight: 600 !important;
}


/* ########## Calculate button */

.st-key-calculate button {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 50px;
  padding: 0 20px;
  font-size: 18px;
  font-weight: bold;
  text-transform: uppercase;
  color: #FFFFFF;
  border: none;
  border-radius: 12px;
  background-color: #252525;
  box-shadow: #2f2f2f 0px 7px 0px 0px;
  transition: 0.15s ease;
}

/* Hover effect */
.st-key-calculate button:hover {
  background-color: #535353;
  transform: translateY(-2px);
}

/* Click effect */
.st-key-calculate button:active {
  box-shadow: none;
  transform: translateY(7px);
}


</style>
""", unsafe_allow_html=True)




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

# Top most title
st.html(
  f"<h1 style='font-size:40px; font-weight:600; text-align: center'>Krishna's GPA Calculator</h1>",
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]
AUDIO_PATH = PROJECT_ROOT / "audio" / "heavenly-music-gaming-sound-effect-hd-mp3cut.mp3"

with open(AUDIO_PATH, "rb") as f:
  audio_data = base64.b64encode(f.read()).decode()

def get_info(current_sem):
  st.html(f"<h1 style='font-size:25px; font-weight:auto; text-align: center'>Enter Your Marks :</h1>",)


  for i, value in current_sem.items():
    if isinstance(value, list):
      col1, col2 = st.columns([2, 1])

      with col1:
        st.markdown(
          f"<p style='font-size:22px; font-weight:600;'>{i}</p>",
          unsafe_allow_html=True
        )

      with col2:
        current_sem[i][1] = st.number_input(
          f"Marks for {i}",
          min_value=0.0,
          value=0.0,
          step=1.0,
          key=i,
          label_visibility="collapsed"
        )

  current_sem["CGPA_old"] = st.number_input(
    "Your CGPA before this semester",
    min_value=0.0,
    max_value=10.0,
    value=0.0,
    step=0.01,
    key="CGPA_old"
  )

  if st.button("Calculate", key="calculate"):
    st.html(f"""
      <audio autoplay>
        <source src="data:audio/mpeg;base64,{audio_data}" type="audio/mpeg">
      </audio>
    """)
    return True
  else:
    return False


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

  # st.code(ascii_text, language=None)

  # Center-align table headers and cells
  st.markdown(
    """
    <style>
    [data-testid="stTable"] th,
    [data-testid="stTable"] td {
      text-align: center !important;
      font-size: 18px !important;
      padding: 12px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
  )

  # Subject results
  st.subheader(f"Semester {sem_num} Results")

  rows = []

  for subject, data in current_sem.items():
    if isinstance(data, list):
      credits, marks, grade, grade_pt, pts_ernd = data

      rows.append({
        "Subject": subject,
        "Credits": credits,
        "Marks": marks,
        "Grade": grade,
        "Grade Point": grade_pt,
        "Points Earned": pts_ernd
      })

  st.markdown("""
  <style>
  [data-testid="stTable"] table {
    width: 100%;
  }

  [data-testid="stMetricLabel"] p {
    font-size: 22px !important;
  }

  [data-testid="stMetricValue"] div {
    font-size: 36px !important;
  }




  [data-testid="stTable"] th,
  [data-testid="stTable"] td {
    text-align: center !important;
    font-size: 18px !important;
    padding: 12px !important;
  }
  </style>
  """, unsafe_allow_html=True)

  st.table(rows)


  # Semester summary
  st.subheader("Semester Summary")

  col1, col2 = st.columns(2)

  col1.metric("SGPA", f"{current_sem['SGPA']:.2f}")
  col2.metric("New CGPA", f"{current_sem['CGPA_new']:.2f}")


if get_info(current_sem):
  print_info(current_sem)
