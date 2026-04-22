#주민번호 검증하기
while True:
    print("="*60)
    print("            1. 주민번호 검증하기",end="     ")
    print("2. 종료")
    print("="*60)

    menu=input("메뉴 선택: ")

    if menu=="2":
        print("종료합니다.")
        break
    elif menu=='1':
        jumin=input("주민번호를 입력하세요: ")

        if len(jumin)!=14 or jumin[6]!='-':
            print("'-'를 포함해서 14자리 숫자로 입력하세요.")
            continue
        front=jumin[:6]
        back=jumin[7:]
        
        if not (front.isdigit() and back.isdigit()):
            print("숫자 형식이 아닙니다. 올바른 주민번호가 아닙니다.")
            continue
        gender_code=back[0]
        if gender_code not in ['1','2','3','4']:
            print("성별코드 오류입니다. 올바른 주민번호가 아닙니다.")
            continue

        number=front+back
        num=[2,3,4,5,6,7,8,9,2,3,4,5]

        total=0
        for i in range(12):
            total+=int(number[i])*num[i]

            
        test=11-(total%11)
        if test==10:
            test=0
        elif test==11:
            test=1

        if test==int(number[-1]):
            print("검증되었습니다. 올바른 주민번호입니다.")
        else:
            print("검증번호 오류입니다. 올바른 주민번호가 아닙니다.")
    else:
        print("잘못된 메뉴입니다. 다시 선택하세요.")
        
            
