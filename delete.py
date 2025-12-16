import pyodbc as od
import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_extras.stylable_container import stylable_container
conn = od.connect(
"Driver={SQL Server};"
"Server=Ahmed-Yasser\SQLEXPRESS;"
"Database=icealex_Project;"
"Trusted_Connection=yes;"
)
cursor = conn.cursor()


def DELETE():
    selected = option_menu(
    menu_title = 'DELETE',
    options = ["Delete Mentors", "Delete Mentee", "Delete Mentor Time Slots","Delete Schedule"] ,
    default_index = 0,
    menu_icon = 'cast',
 
    )
    if selected == "Delete Mentors":
        code = st.text_input("Enter the ID")
        name = st.text_input("Enter the name")
        list=[code, name]
        try:
            if st.button("Delete"):
                cursor.execute("DELETE FROM Mentors WHERE mentor_Code = ? and name = ? ",list)
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')



    if selected == "Delete Mentee":
        code = st.text_input("Enter the ID")
        name = st.text_input("Enter the name")
        list=[code, name]
        try:
            if st.button("Delete"):
                cursor.execute("DELETE FROM Mentors WHERE mentoee_Code = ? and name = ? ",list)
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')



    if selected == "Delete Mentor Time Slots":
        code = st.text_input("Enter the ID")
        day = st.text_input("Enter the day")
        time = st.text_input("Enter time")
        list=[code,day,time]
        try:
            if st.button("Delete"):
                cursor.execute("DELETE FROM MentorTimeSlots WHERE mentor_code = ? and day = ? and time_slot =?)",list)
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID') 


    if selected == "Delete Schedule":
        code_s = st.text_input("Enter the Schedule ID")
        code_r = st.text_input("Enter the Mentor ID")
        code_e = st.text_input("Enter the Mentee ID")
        date = st.text_input("Enter the Date")
        time = st.text_input("Enter the Time")
        list=[code_s,code_r,code_e,date,time]
        try:
            if st.button("Delete"):
                cursor.execute("DELETE FROM Schedule WHERE schedule_id = ? and  mentor_code = ? and  mentee_code = ? and  date = ? and time =? ",list)
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')       
                
