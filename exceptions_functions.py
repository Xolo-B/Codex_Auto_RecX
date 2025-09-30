import pandas as pd
import msoffcrypto
import io

class Exception_Services:
    def __init__(self):
        
        self.password= "NinetyOne91"
        self.file_path = r"C:\Users\sjarodien\OneDrive - Ninety One\Desktop\0.Python_Scripts\excel_spreadsheets\NinetyOne_PLMCASH20250910.xlsx"

    def read_encrypted_excel(self):
        """     
        Reads a password-protected Excel file into a pandas DataFrame.     
        Args:        
        file_path (str): The path to the encrypted Excel file.        
        password (str): The password for the Excel file.     
        Returns:         
        pandas.DataFrame: The decrypted data as a pandas DataFrame.     """
        try:         
            decrypted_workbook = io.BytesIO()         
            with open(self.file_path, 'rb') as file:             
                office_file = msoffcrypto.OfficeFile(file)             
                office_file.load_key(password=self.password)             
                office_file.decrypt(decrypted_workbook)                  # Reset the stream position to the beginning before reading       
                decrypted_workbook.seek(0)                  
                PLM_Cash_Exceptions = pd.read_excel(decrypted_workbook,sheet_name=2)  
                PLM_Cash_Exceptions = PLM_Cash_Exceptions.drop(index=[0,1,2])  
                PLM_Cash_Exceptions = PLM_Cash_Exceptions.reset_index(drop=True)
                PLM_Cash_Exceptions.columns = PLM_Cash_Exceptions.iloc[0]
                PLM_Cash_Exceptions = PLM_Cash_Exceptions.drop(PLM_Cash_Exceptions.index[0]).reset_index(drop=True)
                PLM_Cash_Exceptions = PLM_Cash_Exceptions.drop(PLM_Cash_Exceptions.columns[0], axis=1)
            
        
                return PLM_Cash_Exceptions     
        except Exception as e:         
            print(f"An error occurred: {e}")         
            return None
        
    def get_91_items_to_action(self, PLM_Cash_Exceptions): 
        n91_action_to_be_taken = PLM_Cash_Exceptions[
            (PLM_Cash_Exceptions["Source Owner"].str.lower() == "client") |
            (PLM_Cash_Exceptions["Respondent Reason Code"].str.lower() == "client")
        ]

        return n91_action_to_be_taken
    
    def get_late_investment_check(self, PLM_Cash_Exceptions):
        Late_investment_check=PLM_Cash_Exceptions[(PLM_Cash_Exceptions["Reason Code"]=='Cash Flow Missing3PD') & (PLM_Cash_Exceptions["Explanation"].str.contains("ccd", case=False))&(PLM_Cash_Exceptions["Age"]>1)]
        return Late_investment_check 
    
    def get_corporate_action_oversight(self, PLM_Cash_Exceptions):
        Corporate_Action_oversight=PLM_Cash_Exceptions[(PLM_Cash_Exceptions["Source Owner"]=='CA')]
        return Corporate_Action_oversight
    

    def get_collateral_oversight(self, PLM_Cash_Exceptions):
        collateral_oversight=PLM_Cash_Exceptions[(PLM_Cash_Exceptions ["Source Owner"].str.contains("collateral", case=False, na=False))
                                                 ]
        return collateral_oversight
    

    def get_OTC_oversight(self, PLM_Cash_Exceptions):
        OTC_oversight=PLM_Cash_Exceptions[ PLM_Cash_Exceptions["Source Owner"].str.contains("OTC", case=False, na=False)]
        OTC_oversight
        return OTC_oversight
    
    def get_Call_account_oversight(self, PLM_Cash_Exceptions):
        Call_account_oversight=PLM_Cash_Exceptions[ PLM_Cash_Exceptions["Recon Name"].str.contains("Call", case=False, na=False)]
        Call_account_oversight
        return Call_account_oversight


    
