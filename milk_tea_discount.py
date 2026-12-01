has_membership=input("有会员？(Y/N)")=="Y"
total_price=int(input("总价格是"))
if has_membership:
    if total_price>=20:
        final_price=total_price*0.8
    else:
        final_price=total_price*0.9
else:
    final_price=total_price
print(f"最终价格是{final_price}")
