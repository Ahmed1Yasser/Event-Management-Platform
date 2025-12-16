import pandas as pd
import numpy as np
import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_extras.stylable_container import stylable_container
from add import ADD 
from delete import DELETE
from show import SHOW
st.title("IceAlex")
# navigation bar
selected = option_menu(
    menu_title = 'SELECT',
    options = ["ADD", "SHOW", "DELETE"] ,
    default_index = 0,
    menu_icon = 'cast',
    orientation='horizontal'
)
if selected == "ADD":
    ADD()
elif selected == "SHOW":
   SHOW()
elif selected == "DELETE":
   DELETE()