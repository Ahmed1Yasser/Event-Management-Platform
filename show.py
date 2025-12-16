import pyodbc as od
import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_extras.stylable_container import stylable_container
from pandas import DataFrame
conn = od.connect(
"Driver={SQL Server};"
"Server=Ahmed-Yasser\SQLEXPRESS;"
"Database=icealex_Project;"
"Trusted_Connection=yes;"
)
cursor = conn.cursor()


def SHOW():
    selected = option_menu(
    menu_title = 'SHOW',
    options = ["Show Mentors", "Show Mentee", "Show Mentor Time Slots","Show Schedule"] ,
    default_index = 0,
    menu_icon = 'cast',
 
    )
    if selected == "Show Mentors":
        code = st.text_input("Enter the ID")
        name = st.text_input("Enter the name")
        list=[code, name]
        try:
            if st.button("Show"):
                cursor.execute("SELECT * FROM Mentors WHERE mentor_Code = ? and name = ? ",list)
                st.write(cursor.fetchall())             
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')



    if selected == "Show Mentee":
        code = st.text_input("Enter the ID")
        name = st.text_input("Enter the name")
        list=[code, name]
        try:
            if st.button("Show"):
                cursor.execute("SELECT * FROM Mentors WHERE mentoee_Code = ? and name = ? ",list)
                st.write(cursor.fetchall())
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')



    if selected == "Show Mentor Time Slots":
        code = st.text_input ("Enter the Mentor ID")
        day = st.text_input("Enter the day")
        list=[code,day]
        try:
            if st.button("Show"):
                cursor.execute("SELECT * FROM MentorTimeSlots WHERE mentor_code = ? And day = ?",list)
                st.write(cursor.fetchall())
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID') 


    if selected == "Show Schedule":
        code_s = st.text_input("Enter the Schedule ID")
        code_r = st.text_input("Enter the Mentor ID")
        code_e = st.text_input("Enter the Mentee ID")
        date = st.text_input("Enter the Date")
        time = st.text_input("Enter the Time")
        list=[code_s,code_r,code_e,date,time]
        try:
            if st.button("Show"):
                cursor.execute("SELECT * FROM Schedule WHERE schedule_id = ? and  mentor_code = ? and  mentee_code = ? and  date = ? and time =? ",list)
                st.write(cursor.fetchall())
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')       
                
