import random

#과목별 점수 리스트 초기화
korean_score=[]
english_score=[]
math_score=[]
student_score=[]

#15명의 세 과목 점수 랜덤 배
for _ in range(15):
    kor=random.randint(1,100)
    eng=random.randint(1,100)
    math=random.randint(1,100)
    
    student_score.append([kor,eng,math])
    
    korean_score.append(kor)
    english_score.append(eng)
    math_score.append(math)

print('학번\t국어\t영어\t수학')
for i in range(15):
    print(f"{i+1}\t{student_score[i][0]}\t{student_score[i][1]}\t{student_score[i][2]}")
print("="*40)
korean_score.sort()
english_score.sort()
math_score.sort()
kor_total=sum(korean_score)
eng_total=sum(english_score)
math_total=sum(math_score)

print(f"최고\t{korean_score[-1]}\t{english_score[-1]}\t{math_score[-1]}")
print(f"최저\t{korean_score[0]}\t{english_score[0]}\t{math_score[0]}")
print(f"평균\t{kor_total/15:.2f}\t{eng_total/15:.2f}\t{math_total/15:.2f}")
