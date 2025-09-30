# Custom styles for the Streamlit app and PDF generation

STREAMLIT_STYLE = """
<style>
    .main-container {
        max-width: 1200px;
        padding: 20px;
    }
    
    .two-column {
        display: flex;
        justify-content: space-between;
    }
    
    .column {
        width: 48%;
    }
    
    .data-container {
        background-color: #f8f9fa;
        padding: 15px;
        border-radius: 5px;
        margin-bottom: 20px;
    }
    
    .associated-persons {
        margin-top: 30px;
    }
    
    .rba-summary {
        margin-top: 30px;
        padding: 20px;
        background-color: #e9ecef;
        border-radius: 5px;
    }
    
    .section-header {
        font-weight: bold;
        margin-bottom: 10px;
        color: #0066cc;
    }
</style>
"""

PDF_STYLE = """
<style>
    @page {
        size: A4;
        margin: 2cm;
    }
    
    body {
        font-family: Arial, sans-serif;
        font-size: 12px;
        line-height: 1.4;
    }
    
    .two-column {
        display: flex;
        justify-content: space-between;
    }
    
    .column {
        width: 48%;
    }
    
    .section {
        margin-bottom: 20px;
        padding: 10px;
        border: 1px solid #ddd;
    }
    
    .section-header {
        font-weight: bold;
        margin-bottom: 10px;
        color: #0066cc;
    }
    
    table {
        width: 100%;
        border-collapse: collapse;
        margin-top: 20px;
    }
    
    th, td {
        border: 1px solid #ddd;
        padding: 8px;
        text-align: left;
    }
    
    th {
        background-color: #f8f9fa;
    }
    
    .rba-summary {
        margin-top: 30px;
        padding: 15px;
        background-color: #f8f9fa;
    }
</style>
"""
