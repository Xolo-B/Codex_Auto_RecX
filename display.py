import streamlit as st
import pandas as pd

# It's good practice to import any specific column_config types you might use directly
# from streamlit.column_config import TextColumn, NumberColumn, DateColumn # etc.
# For now, st.column_config.TextColumn is used dynamically.

class AppStyler:
    """
    A class to manage and apply custom CSS styling and render common styled UI elements
    for a Streamlit application.
    """

    # Store the CSS as a class attribute
    # --- PASTE THE FULL CSS FROM YOUR PREVIOUS apply_custom_styling() HERE ---
    # For brevity, I've used placeholders like /* ... css from previous ... */
    # Make sure to copy the actual CSS content. Example for one:
    _COMMON_STYLES = """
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
            border-color: #191919; /* This might not have an effect without a border style */
        }

        .form-row {
            display: flex;
            align-items: center;
            width: 30%; /* This seems too narrow for general use, might be specific to a layout */
            margin-bottom: 2px;
            gap: 0rem; /* Reduced gap for tighter forms */
        }

        .form-label {
            min-width: 100px; /* Adjust as needed */
            padding: 2px 0;
            text-transform: uppercase;
            font-size: 0.9em;
            font-weight: 600;
        }
        .section-label{
            margin-top: 1.3em;
            min-width: 100px; /* Can be removed if full width is desired */
            padding: 2px 0;
            text-transform: uppercase;
            font-size: 1.3em;
            font-weight: 600;
            margin-bottom: 1em; /* Reduced margin-bottom */
        }

        /* Section Headers */
        .section-header {
            margin-bottom: 15px;
            /* max-width: 80% !important; /* Consider if !important is truly needed */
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
            /* max-width: 85% !important; */
        }

        /* RBA Section */
        .rba-section {
            display: flex;
            justify-content: flex-start;
            margin-top: 40px;
            width: 100%;
        }

        .rba-content {
            /* width: 40%; /* This might be too restrictive */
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
            /* max-width: 95% !important; */
        }

        .rba-label {
            min-width: 150px; /* Adjusted min-width */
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
        /* .st-b7 { /* This is a very specific Streamlit internal class, prone to break with updates */
        /*    background-color: rgb(249,249, 249) !important;
        /*    max-width: 100% !important;
        /* }

        /* More robust way to target text inputs if needed, but Streamlit's own theming is preferred */
        div[data-testid="stTextInput"] input {
            border: none !important; /* Use with caution, can remove useful visual cues */
            background-color: transparent; /* Might make input hard to see */
            font-size: 0.9em !important; /* Adjust font size */
        }

        div[data-testid="stTextInput"] > label {
            font-size: 0.8em !important; /* Adjust label font size */
        }

        div[data-testid="stSelectbox"] div[data-baseweb="select"] {
            border: none !important;
            background-color: transparent !important;
            border-radius: 0 !important;
        }

        div[data-testid="stSelectbox"] > label { /* Target selectbox label */
             font-size: 0.8em !important;
        }
        div[data-testid="stSelectbox"] > div > div { /* Target selectbox value display */
            font-size: 0.9em;
            background-color: transparent;
            /* max-width: 75%; /* This might truncate visible selection */
        }

        /* Removed .stVerticalBlock overrides as they can be too broad. Adjust layout with st.columns if needed. */
        .stVerticalBlock {
            width: 100%;
            display: flex;
            flex: 1 1 0%;
            flex-direction: column;
            gap: 0.2rem;
            margin-right: 5rem;
    }
        div[data-testid="stVerticalBlock"] > div {
        padding-top: 0 !important;
        padding-bottom: 0 !important;
    }
    
        /* Layout Adjustments - Use with caution, can affect all elements */
        /* .element-container {
        /*    margin: 0 !important;
        /*    padding: 0 !important;
        /* }

        /* .stButton {
        /*    margin: 0 !important;
        /*    padding: 0 !important;
        /* }

        /* div[data-testid="stVerticalBlock"] > div {
        /*    padding-top: 0 !important;
        /*    padding-bottom: 0 !important;
        /* }

        .middle-column { /* If used with st.columns, this is fine */
            background-color: transparent;
            padding: 0 8px;
            /* width: 20%; /* Width is better controlled by st.columns spec */
            margin: 0 1rem; /* Adjusted margin */
        }
        /* Associated Persons Section */

        .associated-persons-header{
            margin-bottom: 15px;
            margin-top: 25px;
            padding-bottom: 5px;
            border-bottom: 1px solid #dee2e6;
            font-weight: bold;
            text-transform: uppercase;
            color: #1D4F4F;
            font-size: 1.5em; /* Adjusted size */
        }
        .screenres-header{
            margin-bottom: 15px;
            margin-top: 2em;
            padding-bottom: 5px;
            border-bottom: 1px solid #dee2e6;
            font-weight: bold;
            text-transform: uppercase;
            color:#1D4F4F;
            font-size: 1.7em; /* Adjusted size */
        }
        .screenres-persons-header{
            margin-bottom: 15px;
            margin-top: 2em;
            padding-bottom: 5px;
            border-bottom: 1px solid #dee2e6;
            font-weight: bold;
            text-transform: uppercase;
            color: #681500;
            font-size: 1.7em; /* Adjusted size */
        }
        .card {
            background-color: #EEBFD8; /* Consider a lighter shade for better contrast if text is dark */
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            padding: 15px; /* Adjusted padding */
            margin: 10px 0; /* Adjusted margin */
            text-align: left;
            /* width: 450px; /* Consider making it responsive or removing fixed width */
            display: block; /* Changed to block for better flow in columns */
        }
        .card:hover {
            background-color: #C8F7EE; /* This is a very different color, ensure it fits */
        }
        .card-title {
            font-size: 1.1em; /* Adjusted size */
            font-weight: bold;
            color : #591739;
            margin-bottom: 10px;
        }
        .card-content {
            font-size: 1em; /* Adjusted size */
            text-transform: uppercase;
            color : #591739;

        div[data-testid="stElementContainer"] {
            margin-top: 0 !important;
            margin-bottom: 0 !important;
            padding-top: 0 !important;
            padding-bottom: 0 !important;
            }
        .st-emotion-cache-4cns40
        {
            width: 0px;
            position: relative;
        }
        
        </style>
    """


    @staticmethod
    def apply_global_styles():
        """Applies the common CSS styles to the Streamlit application."""
        st.markdown(AppStyler._COMMON_STYLES, unsafe_allow_html=True)

    @staticmethod
    def section_header(title: str):
        """Renders a standard section header."""
        st.markdown(f'<div class="section-header">{title.upper()}</div>', unsafe_allow_html=True)

    @staticmethod
    def fica_title_banner(title: str = "FICA UPDATE"):
        """Renders the FICA title banner."""
        st.markdown(f'<div class="fica-title">{title.upper()}</div>', unsafe_allow_html=True)

    @staticmethod
    def screening_results_header(title: str = "SCREENING RESULTS"):
        """Renders the header for screening results."""
        st.markdown(f'<div class="screenres-persons-header">{title.upper()}</div>', unsafe_allow_html=True)

    @staticmethod
    def associated_persons_main_header(title: str = "ASSOCIATED PERSONS"):
        """Renders the main header for associated persons or similar content like documents."""
        st.markdown(f'<div class="screenres-header">{title.upper()}</div>', unsafe_allow_html=True)
    
    @staticmethod
    def documents_main_header(title: str = "DOCUMENTS"):
        """Renders the main header for associated persons or similar content like documents."""
        st.markdown(f'<div class="screenres-header">{title.upper()}</div>', unsafe_allow_html=True)

    @staticmethod
    def begin_rba_assessment_section():
        """
        Starts the RBA assessment section layout.
        This must be used with 'with' statement or followed by context manager logic.
        Returns the columns for layout.
        """
        st.markdown('<div class="rba-section">', unsafe_allow_html=True)
        left_col, right_col = st.columns([0.4, 0.6]) # Consider making ratios configurable

        # It's tricky to return a context manager directly from a static method
        # without more complex class structure. For simplicity, we'll have the user
        # manage the 'with left_col:' and the closing divs.
        # Or, we can make this method yield the column.

        return left_col, right_col # Caller uses 'with left_col:'

    @staticmethod
    def begin_rba_content(column_context):
        """
        Begins the RBA content block within a given column.
        To be used like: AppStyler.begin_rba_content(left_col)
        Then add content. End with AppStyler.end_rba_content()
        """
        # This function is a bit tricky if we want to use 'with'.
        # A simpler approach is just to print the markdown.
        # The user of the class will need to manage the column context.
        # This function might be better if it were part of an instance that holds state,
        # or if the user explicitly calls start and end.
        # For now, let's assume it's used within a 'with column_context:' block.
        st.markdown('<div class="rba-content">', unsafe_allow_html=True)

    @staticmethod
    def rba_assessment_title(title: str = "RBA ASSESSMENT"):
        """Renders the RBA assessment title within the RBA content."""
        st.markdown(f'<div class="rba-header">{title.upper()}</div>', unsafe_allow_html=True)

    @staticmethod
    def end_rba_content_and_section():
        """Closes the rba-content and rba-section divs."""
        st.markdown('</div>', unsafe_allow_html=True) # Closes rba-content
        st.markdown('</div>', unsafe_allow_html=True) # Closes rba-section


    @staticmethod
    def asterisk_note(text: str):
        """Renders an asterisk note."""
        st.markdown(f'<div class="asterisk-note">{text}</div>', unsafe_allow_html=True)

    @staticmethod
    def bulk_remediation_note(text: str = "Bulk Remediation- Implement new Client Risk Rating/RMCP."):
        """Renders the bulk remediation note."""
        st.markdown(f'<div class="bulk-remediation">{text}</div>', unsafe_allow_html=True)

    # Optional: for the middle column if it's just a styled container
    @staticmethod
    def middle_column_container_start():
        st.markdown('<div class="form-container middle-column">', unsafe_allow_html=True)

    @staticmethod
    def middle_column_container_end():
        st.markdown('</div>', unsafe_allow_html=True)

   

def apply_custom_styling():
    """
    Applies custom CSS styles to the Streamlit application.
    This function should be called once at the beginning of the Streamlit app.
    """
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
            /* border-color: #191919; /* This might not have an effect without a border style */
        }

        .form-row {
            display: flex;
            align-items: center;
            /* width: 30%; /* This seems too narrow for general use, might be specific to a layout */
            margin-bottom: 2px;
            gap: 1rem; /* Reduced gap for tighter forms */
        }

        .form-label {
            min-width: 100px; /* Adjust as needed */
            padding: 2px 0;
            text-transform: uppercase;
            font-size: 0.9em;
            font-weight: 600;
        }
        .section-label{
            margin-top: 1.3em;
            min-width: 100px; /* Can be removed if full width is desired */
            padding: 2px 0;
            text-transform: uppercase;
            font-size: 1.3em;
            font-weight: 600;
            margin-bottom: 1em; /* Reduced margin-bottom */
        }

        /* Section Headers */
        .section-header {
            margin-bottom: 15px;
            /* max-width: 80% !important; /* Consider if !important is truly needed */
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
            /* max-width: 85% !important; */
        }

        /* RBA Section */
        .rba-section {
            display: flex;
            justify-content: flex-start;
            margin-top: 40px;
            width: 100%;
        }

        .rba-content {
            /* width: 40%; /* This might be too restrictive */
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
            /* max-width: 95% !important; */
        }

        .rba-label {
            min-width: 150px; /* Adjusted min-width */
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
        /* .st-b7 { /* This is a very specific Streamlit internal class, prone to break with updates */
        /*    background-color: rgb(249,249, 249) !important;
        /*    max-width: 100% !important;
        /* }

        /* More robust way to target text inputs if needed, but Streamlit's own theming is preferred */
        div[data-testid="stTextInput"] input {
            border: none !important; /* Use with caution, can remove useful visual cues */
            background-color: transparent; /* Might make input hard to see */
            font-size: 0.9em !important; /* Adjust font size */
        }

        div[data-testid="stTextInput"] > label {
            font-size: 0.8em !important; /* Adjust label font size */
        }

        div[data-testid="stSelectbox"] div[data-baseweb="select"] {
            border: none !important;
            background-color: transparent !important;
            border-radius: 0 !important;
        }

        div[data-testid="stSelectbox"] > label { /* Target selectbox label */
             font-size: 0.8em !important;
        }
        div[data-testid="stSelectbox"] > div > div { /* Target selectbox value display */
            font-size: 0.9em;
            background-color: transparent;
            /* max-width: 75%; /* This might truncate visible selection */
        }

        /* Removed .stVerticalBlock overrides as they can be too broad. Adjust layout with st.columns if needed. */

        /* Layout Adjustments - Use with caution, can affect all elements */
        /* .element-container {
        /*    margin: 0 !important;
        /*    padding: 0 !important;
        /* }

        /* .stButton {
        /*    margin: 0 !important;
        /*    padding: 0 !important;
        /* }

        /* div[data-testid="stVerticalBlock"] > div {
        /*    padding-top: 0 !important;
        /*    padding-bottom: 0 !important;
        /* }

        .middle-column { /* If used with st.columns, this is fine */
            background-color: transparent;
            padding: 0 8px;
            /* width: 20%; /* Width is better controlled by st.columns spec */
            margin: 0 1rem; /* Adjusted margin */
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
            font-size: 1.5em; /* Adjusted size */
        }
        .screenres-persons-header{
            margin-bottom: 15px;
            margin-top: 2em;
            padding-bottom: 5px;
            border-bottom: 1px solid #dee2e6;
            font-weight: bold;
            text-transform: uppercase;
            color: #681500;
            font-size: 1.5em; /* Adjusted size */
        }
        .card {
            background-color: #FFD38A; /* Consider a lighter shade for better contrast if text is dark */
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            padding: 15px; /* Adjusted padding */
            margin: 10px 0; /* Adjusted margin */
            text-align: left;
            /* width: 450px; /* Consider making it responsive or removing fixed width */
            display: block; /* Changed to block for better flow in columns */
        }
        .card:hover {
            background-color: #e0e0e0; /* This is a very different color, ensure it fits */
        }
        .card-title {
            font-size: 1.1em; /* Adjusted size */
            font-weight: bold;
            color : #AC6A00;
            margin-bottom: 10px;
        }
        .card-content {
            font-size: 1em; /* Adjusted size */
            text-transform: uppercase;
            color : #9D6300;
        }
        </style>
    """, unsafe_allow_html=True)


def display_rba_data_section(
    section_title_text: str,
    data_fetch_func,
    df_height_func,
    header_class: str = "section-label",
    fetch_func_args: tuple = (),
    fetch_func_kwargs: dict = None,
    filter_condition_func=None,
    use_column_config_for_integers: bool = True # New flag
)-> pd.DataFrame:
    """
    Handles the logic for displaying a section of RBA data in a Streamlit app.
    (Docstring from previous version)
    """
    if fetch_func_kwargs is None:
        fetch_func_kwargs = {}

    st.markdown(f'<div class="{header_class}">{section_title_text}</div>', unsafe_allow_html=True)

    try:
        df_raw = data_fetch_func(*fetch_func_args, **fetch_func_kwargs)
        if not isinstance(df_raw, (pd.DataFrame, type(None))):
            st.error(f"Data fetch function for '{section_title_text}' did not return a DataFrame or None.")
            return
    except Exception as e:
        st.error(f"Error fetching data for '{section_title_text}': {e}")
        return

    df_to_display = df_raw
    if filter_condition_func and df_raw is not None and not df_raw.empty:
        try:
            df_to_display = filter_condition_func(df_raw)
            if not isinstance(df_to_display, (pd.DataFrame, type(None))):
                 st.error(f"Filter function for '{section_title_text}' did not return a DataFrame or None.")
                 return
        except Exception as e:
            st.error(f"Error applying filter for '{section_title_text}': {e}")
            return

    if df_to_display is not None and not df_to_display.empty:
        column_configuration = {}
        temp_df_for_display = df_to_display.copy() # Work on a copy if we might modify it

        if use_column_config_for_integers:
            for col_name in temp_df_for_display.columns:
                if pd.api.types.is_integer_dtype(temp_df_for_display[col_name].dtype):
                    column_configuration[col_name] = st.column_config.TextColumn(
                        label=str(col_name)
                    )
        else: # Fallback or alternative: convert int columns to string in the DataFrame
            for col_name in temp_df_for_display.columns:
                if pd.api.types.is_integer_dtype(temp_df_for_display[col_name].dtype):
                    try:
                        temp_df_for_display[col_name] = temp_df_for_display[col_name].apply(lambda x: f'{x}' if pd.notnull(x) else x)
                    except Exception as e:
                        st.warning(f"Could not convert column {col_name} to string: {e}")


        try:
            calculated_height = df_height_func(temp_df_for_display)
        except Exception as e:
            st.warning(f"Error calculating height for '{section_title_text}', using default. Error: {e}")
            calculated_height = 300

        st.dataframe(
            temp_df_for_display, # Use the (potentially modified) copy
            height=calculated_height,
            column_config=column_configuration if column_configuration and use_column_config_for_integers else None
        )
        return temp_df_for_display
    else:
        st.info(f"No data to display for '{section_title_text}'.")
    



def display_custom_header(title_text: str, header_class: str = "section-label"):
    """
    Displays a styled section header in Streamlit.
    (Docstring from previous version)
    """
    st.markdown(f'<div class="{header_class}">{title_text}</div>', unsafe_allow_html=True)

def df_height(df, row_height=30, header_height=40, max_height=600):
    """
    Calculates an appropriate height in pixels for displaying a DataFrame in Streamlit.

    Parameters:
        df (pd.DataFrame): The DataFrame to display.
        row_height (int): Approximate height per row in pixels.
        header_height (int): Height of the header in pixels.
        max_height (int): Maximum allowed height in pixels.

    Returns:
        int: The height to use in st.dataframe.
    """
    if df is None or df.empty:
        return header_height + 10  # Minimum height for an empty DataFrame

    row_count = df.shape[0]
    calculated_height = header_height + (row_count * row_height) + 10  # +10 padding

    return min(calculated_height, max_height)