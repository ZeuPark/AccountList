#회원관리 - 회원번호, 회원아이디, 패스워드, 이름, 전화번호, 이메일

from AccountManager import AccountManager

class NewAccount:

    def __init__(self, accountManager : AccountManager):
        #여기는 변수를 놓는 곳이다 
        self.am = accountManager

    
    def newAccountList(self):
        accountInfo = {}

        accountInfo["userID"]= self.newAccountId()
        accountInfo["userPW"]= self.newAccountPassword()
        accountInfo["userAccountName"]= self.newAccountName()
        accountInfo["userPhonenumber"]= self.newAccountPhonenumber()
        accountInfo["userEmail"]= self.newAccountEmail()
        accountInfo["userAccountNumber"]= self.newAccountNumber()

        self.am.accountList.append(accountInfo)
        
    

    def newAccountNumber(self):
        user = len(self.am.accountList) + 1
        return user
        #회원번호는 리스트의 길이 + 1로 설정
        

    def newAccountId(self):
        user = input("ID를 적어주세요! : ")
        return user


    def newAccountPassword(self):
        user = input("PW를 적어주세요! : ")
        return user


    def newAccountName(self):
        self.user = input("이름을 적어주세요! : ")
        return self.user


    def newAccountPhonenumber(self):
        user = input("전화번호를 적어주세요! : ")
        return user

    def newAccountEmail(self):
        user = input("E-mail을 적어주세요! : ")
        return user
    

    