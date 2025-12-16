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


def ADD():
    selected = option_menu(
    menu_title = 'ADD',
    options = ["Add Mentors", "Add Mentee", "Add Mentor Time Slots","Add Schedule"] ,
    default_index = 0,
    menu_icon = 'cast',
 
    )
    if selected == "Add Mentors":
        code = st.text_input("Enter the ID")
        name = st.text_input("Enter the name")
        gender = st.selectbox("Enter the gender",("Male", "Female"))
        org = st.text_input("Enter the organization name")
        expertise = st.text_input("Enter expertise")
        list=[code, name, gender, org, expertise]
        try:
            if st.button("ADD"):
                cursor.execute("INSERT INTO Mentors (mentor_code,name, gender, organization, expertise) VALUES (?,?,?,?,?)",list)
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')



    if selected == "Add Mentee":
        code = st.text_input("Enter the ID")
        name = st.text_input("Enter the name")
        gender = st.selectbox("Enter the gender",("Male", "Female"))
        needs = st.text_input("Enter needs")
        list=[code, name, gender, needs]
        try:
            if st.button("ADD"):
                cursor.execute("INSERT INTO Mentees (mentee_code,name, gender, needs) VALUES (?,?,?,?)",list)
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID')



    if selected == "Add Mentor Time Slots":
        code = st.text_input("Enter the ID")
        day = st.date_input("Enter the day")
        time = st.time_input("Enter time")
        list=[code,day,time]
        try:
            if st.button("ADD"):
                cursor.execute("INSERT INTO MentorTimeSlots (mentor_code,day, time_slot) VALUES (?,?,?)",list)
                conn.commit()
        except od.IntegrityError:
            st.error('Invalid ID') 


    if selected == "Add Schedule":
        code_s = st.text_input("Enter the Schedule ID")
        code_r = st.text_input("Enter the Mentor ID")
        code_e = st.text_input("Enter the Mentee ID")
        chall = st.text_input("Enter the Challenge field")
        date = st.text_input("Enter the Date")
        time = st.text_input("Enter the Time")
        end_time =st.text_input("Enter the End Time")
        location = st.text_input("Enter the location")
        dateofevents =st.text_input("Enter the Date of The Event")
        confirmation =st.text_input("Enter the Confirmation")
        list=[code_s,code_r,code_e,chall,date,time,end_time,location,dateofevents,confirmation]
        list2=[code_r,date,time]
        try:
            if st.button("ADD"):
                cursor.execute("SELECT * FROM MentorTimeSlots WHERE mentor_code = ? and day = ? and time_slot =?",list2)
                list3 = cursor.fetchall()
                if (str(list2[0]) == str(list3[0][0]) and str(list2[1]) == str(list3[0][1]) and str(list2[2]) == str(list3[0][2])):
                    st.write("Take another time")
                else:
                    cursor.execute("INSERT INTO Schedule (schedule_id, mentor_code, mentee_code, challenge_field, date, time,end_time,location, dateofevents , confirmation) VALUES (?,?,?,?,?,?,?,?,?,?)",list)
                    conn.commit()
                    st.write((list2[0] == list3[0][0] and list2[1]==list3[0][1] and list2[2]==list3[0][2]))
        except od.IntegrityError:
            st.error('Invalid ID')
        except  IndexError:
            st.write("Take another time")

                
