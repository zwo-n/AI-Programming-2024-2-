import math # 소수점 내림을 위한 라이브러리 호출

#skeleton code
def main():
    annualRateOfInterest, monthlyPayment, begBalance = inputData()
    (intForMonth, redOfPrincipal, endBalance)= calculateValues(annualRateOfInterest, monthlyPayment, begBalance)
    displayOutput(intForMonth, redOfPrincipal, endBalance)

# 각각 float로 입력 받기
def inputData():
    annualRateOfInterest = float(input("annual rate of interest: "))
    monthlyPayment = float(input("Enter monthly payment: "))
    begBalance = float(input("Enter beg. of month balance: "))
    return annualRateOfInterest,monthlyPayment,begBalance

# intForMonth(지불해야할 월 이자액) : annualRateOfInterest가 연이자율이므로 (연이자율 / 12(개월) / 100(백분율이므로) * 시작 잔액)으로 계산
# redOfPricipal(원금 감소액) : 매월 납부액 - 지불해야하는 월 이자액
# endBalance(월말 잔액) : 시작 잔액 - 원금 감소액
def calculateValues(annualRateOfInterest, monthlyPayment, begBalance):
    intForMonth = annualRateOfInterest/1200 * begBalance
    intForMonth = math.floor(intForMonth * 100) / 100 # 소수 두자리 수까지 내림.
    redOfPrincipal = monthlyPayment - intForMonth
    endBalance = begBalance - redOfPrincipal
    return intForMonth, redOfPrincipal, endBalance

# format을 이용해 결과값 반환
def displayOutput(intForMonth, redOfPrincipal, endBalance):
    print("Interest paid for the month: ${:,.2f}".format(intForMonth))
    print("Reduction of principal: ${:,.2f}".format(redOfPrincipal))
    print("End of month balance: ${:,.2f}".format(endBalance))

main()


