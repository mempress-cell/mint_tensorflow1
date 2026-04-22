#예약이 끝난 좌석은 1로, 예약이 안된 좌석은 0으로 나타냄

seats=[0]*20

while True:
    answer = input("좌석을 예약하시겠습니까? (y 또는 n): ").lower()
    if answer=='n':
        print("예약 시스템을 종료합니다.")
        break
    if answer.isdigit():
        continue
    print("="*60)

    for i in range(1,21):
        print(f"{i:2}", end=' ')
    print()

    for seat in seats:
        print(f"{seat:2}", end=' ')
    print()
    print("="*60)


    num=int(input("좌석 번호를 입력하세요: "))
    if num<1 or num>20:
        print("1부터 20 사이의 번호를 입력하세요.")
        continue
    if seats[num-1]==1:
        print(f"{num}번 좌석은 이미 예약되었습니다.")
    else:
        seats[num-1]=1
        print(f"{num}번 좌석이 예약되었습니다.")
    
    
