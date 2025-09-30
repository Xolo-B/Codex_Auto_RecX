import streamlit as st
import tempfile
import pandas as pd
import icecream as ic
import pprint
from exceptions_functions import Exception_Services
#from pdf_generator import PDFGenerator
from styles import STREAMLIT_STYLE, PDF_STYLE


# Page config
st.set_page_config(
    page_title=" AutoRecX ",
    layout="wide"
)


# Add CSS for styling
st.markdown("""
    <style>
    /* Logo Placeholder */
    .logo-placeholder {
        width: 150px;
        height: 60px;
        border: 1px solid #ccc;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0px 0;
        color: #666;
        font-size: 12px;
        position: absolute;
        top: 0px;
        left: 0px;
    }

    /* General Styles */
    html {
        font-size: 0.78em;
        padding: 0.5em;
    }

    /* Form Elements */
    .form-container {
        border-radius: 5px;
        margin-bottom: 0px;
        border-color: #191919;
    }

    .form-row {
        display: flex;
        align-items: center;
        width: 30%;
        margin-bottom: 2px;
        gap: 2rem;
    }

    .form-label {
        min-width: 100px;
        padding: 2px 0;
        text-transform: uppercase;
        font-size: 0.9em;
        font-weight: 600;
    }
    .section-label{
        margin-top: 1.3em;
        min-width: 100px;
        padding: 2px 0;
        text-transform: uppercase;
        font-size: 1.3em;
        font-weight: 600;
        margin-bottom: 2em;
            

            
            
     }

    /* Section Headers */
    .section-header {
        margin-bottom: 15px;
        max-width: 80% !important;
        margin-top: 25px;
        padding-bottom: 5px;
        border-bottom: 1px solid #dee2e6;
        font-weight: bold;
        text-transform: uppercase;
        color: #1D4F4F;
        font-size: 1.2em;
    }

    .fica-title {
        background-color: #1e4e4e;
        color: white;
        padding: 10px;
        margin-top: 40px;
        margin-bottom: 20px;
        text-align: left;
        font-weight: bold;
        text-transform: uppercase;
        max-width: 85% !important;
    }

    /* RBA Section */
    .rba-section {
        display: flex;
        justify-content: flex-start;
        margin-top: 40px;
        width: 100%;
    }

    .rba-content {
        width: 40%;
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 5px;
    }

    .rba-header {
        background-color: #1e4e4e;
        color: white;
        padding: 10px;
        margin-bottom: 20px;
        font-weight: bold;
        text-transform: uppercase;
        max-width: 95% !important;
    }

    .rba-label {
        min-width: 200px;
        padding: 5px 0;
        text-transform: uppercase;
        font-size: 0.8em;
    }

    .bulk-remediation {
        color: #19A68C;
        margin-top: 20px;
        font-size: 0.9em;
        margin-bottom: 15px;
    }

    .asterisk-note {
        font-style: italic;
        font-size: 0.8em;
        color: #666;
        margin-top: 10px;
    }

    /* Streamlit Overrides */
    .st-b7 {
        background-color: rgb(249,249, 249) !important;
        max-width: 100% !important;
    }

    .stTextInput > div > div {
        padding-top: 0px;
        padding-bottom: 0px;
    }
    

    .stTextInput input {
        border: none !important;
        background-color: transparent;
    }

    .stTextInput > label {
        font-size: 9px !important;
    }

    .stTextInput > div > input {
        font-size: 9px !important;
        background-color: transparent;
    }

    .stSelectbox div[data-baseweb="select"] {
        border: none !important;
        background-color: transparent !important;
        border-radius: 0 !important;
    }

    .stSelectbox > div > div {
        font-size: 9px; 
        background-color: transparent;
        max-width: 75%;  
    }

    .stVerticalBlock {
        width: 100%;
        display: flex;
        flex: 1 1 0%;
        flex-direction: column;
        gap: 0.2rem;
        margin-right: 5rem;
    }

    /* Layout Adjustments */
    .element-container {
        margin: 0 !important;
        padding: 0 !important;
    }

    .stButton {
        margin: 0 !important;
        padding: 0 !important;
    }

    div[data-testid="stVerticalBlock"] > div {
        padding-top: 0 !important;
        padding-bottom: 0 !important;
    }

    .middle-column {
        background-color: transparent;
        padding: 0 8px;
        width: 20%;
        margin: 2rem;
    }
    /* Associated Persons Section */
    .associated-persons-header {
        margin-bottom: 15px;
        margin-top: 25px;
        padding-bottom: 5px;
        border-bottom: 1px solid #dee2e6;
        font-weight: bold;
        text-transform: uppercase;
        color: #1D4F4F;
        font-size: 2em;
    }
    .screenres-persons-header{
        margin-bottom: 15px;
        margin-top: 2em;
        padding-bottom: 5px;
        border-bottom: 1px solid #dee2e6;
        font-weight: bold;
        text-transform: uppercase;
        color: #681500;
        font-size: 2em;
  
            }
    .card {
            background-color: #FFD38A;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            padding: 20px;
            margin: 10px;
            text-align: left ;
            width: 450px;
            display: inline-block;
        }
        .card:hover {
            background-color: #e0e0e0;
        }
        .card-title {
            font-size: 12px;
            font-weight: bold;
            color : #AC6A00;
            margin-bottom: 10px;
        }
        .card-content {
            font-size: 12px;
            text-transform: uppercase; /* Set title to uppercase */
            color : #9D6300;

        }
    </style>
    
""", unsafe_allow_html=True)

# Add logo placeholder
st.image("LOGO.png", width=150, caption="")

# Title
st.title("PLM Cash Exceptions")

# Insert containers separated into tabs:
tab1, tab2 , tab3 , tab4 , tab5 , tab6 = st.tabs(["91 action to be taken ",
                                                   "Late investment check", 
                                                   "Corporate Action oversight ",
                                                     "Collateral oversight","OTC oversight",
                                                     "Call account oversight"
])

exception_services = Exception_Services()
PLM_Cash_Exceptions = exception_services.read_encrypted_excel()
    #print( PLM_Cash_Exceptions )

with tab1 : 

    st.markdown('<div class="section-header">Items to be Actioned </div>', unsafe_allow_html=True)
     

    n91_action_to_be_taken = exception_services.get_91_items_to_action(PLM_Cash_Exceptions)
    #print( n91_action_to_be_taken)

    if n91_action_to_be_taken.empty:
        st.info("No Items Found.")
    else:
        st.dataframe(n91_action_to_be_taken)


with tab2 : 

    st.markdown('<div class="section-header">Items to be Actioned </div>', unsafe_allow_html=True)
     

    Late_investment_check = exception_services.get_late_investment_check(PLM_Cash_Exceptions)
    #print( Late_investment_check)

    if Late_investment_check.empty:
        st.info("No Items Found.")
    else:
        st.dataframe(Late_investment_check)


with tab3 : 

    st.markdown('<div class="section-header">Items to be Actioned </div>', unsafe_allow_html=True)
     

    corporate_action_oversight = exception_services.get_corporate_action_oversight(PLM_Cash_Exceptions)
    #print(corporate_action_oversight)

    if corporate_action_oversight.empty:
        st.info("No Items Found.")
    else:
        st.dataframe(corporate_action_oversight)



with tab4 : 

    st.markdown('<div class="section-header">Items to be Actioned </div>', unsafe_allow_html=True)
     

    collateral_oversight = exception_services.get_collateral_oversight(PLM_Cash_Exceptions)
    #print(collateral_oversight)

    if collateral_oversight.empty:
        st.info("No Items Found.")
    else:
        st.dataframe(collateral_oversight)


with tab5 : 

    st.markdown('<div class="section-header">Items to be Actioned </div>', unsafe_allow_html=True)
     

    OTC_oversight = exception_services.get_OTC_oversight(PLM_Cash_Exceptions)
    #print(OTC_oversight)

    if OTC_oversight.empty:
        st.info("No Items Found.")
    else:
        st.data_editor(OTC_oversight)



with tab6 : 

    st.markdown('<div class="section-header">Items to be Actioned </div>', unsafe_allow_html=True)
     

    Call_account_oversight = exception_services.get_Call_account_oversight(PLM_Cash_Exceptions)
    #print(Call_account_oversight)

    if Call_account_oversight.empty:
        st.info("No Items Found.")
    else:
        st.data_editor(Call_account_oversight)



    