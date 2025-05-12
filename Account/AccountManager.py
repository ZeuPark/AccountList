import pickle
import os

class AccountManager:

    def __init__(self):
        self.accountList = []

    def getAccountList(self):
        return self.accountList
    
    def viewAccountList(self):
        for account in self.accountList:
            print(f"Account number : {account["userAccountNumber"]}, ID : {account["userID"]}, PW : {account["userPW"]}, Name : {account["userAccountName"]}, Phonenumber : {account["userPhonenumber"]}, Email : {account["userEmail"]}")

    def saveAccounts(self, filename="accounts.pkl"):
        with open(filename, "wb") as f:
            pickle.dump(self.accountList, f)
        print("계정 정보가 저장되었습니다.")

    def loadAccounts(self, filename="accounts.pkl"):
        if os.path.exists(filename):
            with open(filename, "rb") as f:
                self.accountList = pickle.load(f)
            print("계정 정보가 불러와졌습니다.")
        else:
            print("저장된 파일이 없습니다.")

    def resetAccounts(self):
        self.accountList = []
        print("계정 리스트가 초기화되었습니다.")

            
    