# purchase price 와 sell price float로 우선 입력받기
pur_price = float(input("Enter purchase price: "))
sell_price = float(input("Enter selling price: "))

# 주어진 식에 맞게 필요한 값 계산하기
markup = sell_price - pur_price
per_markup = markup/pur_price * 100
pro_margin = markup/sell_price * 100

# format을 이용해 결과 출력하기 
# profit margin은 소수점 둘째자리까지 출력하도록 함
print("Markup: ${:}".format(markup))
print("Percentage markup: {:}%".format(per_markup))
print("Profit margin: {:.2f}%".format(pro_margin))