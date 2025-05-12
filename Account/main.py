from NewAccount import NewAccount
from AccountManager import AccountManager
from Community import Community

def main():
    am = AccountManager()
    na = NewAccount(am)

    while True:
        print("1. 회원 등록")
        print("2. 전체 회원 보기")
        print("3. 회원 목록 저장")
        print("4. 회원 목록 불러오기")
        print("5. 회원 목록 초기화")
        print("0. 종료")

        choice = input("원하시는 메뉴를 선택해주세요 : ")

        if choice == "1":
            na.newAccountList()
        elif choice == "2":
            am.viewAccountList()
        elif choice == "3":
            am.saveAccounts()
        elif choice == "4":
            am.loadAccounts()
        elif choice == "5":
            am.resetAccounts()
        elif choice == "0":
            print("종료합니다")
            return
        else:
            print("잘못된 입력입니다. 다시 선택해주세요")



if __name__ == "__main__":
    main()