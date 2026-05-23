count_laptop = 0
count_phone = 0
count_tablet = 0

while True:
    print("\n============ MENU ============")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    choose = int(input("Mời bạn nhập lựa chọn (1-5): "))

    if choose == 1:
        print("========== BÁO CÁO TỒN KHO ==========")

        print(f"Số lượng laptop hiện có: {count_laptop}")
        print(f"Số lượng phone hiện có: {count_phone}")
        print(f"Số lượng tablet hiện có: {count_tablet} ")

        print("\n===== BIỂU ĐỒ TỒN KHO =====")

        print(f"Laptop ({count_laptop}): ", end="")
        for i in range(count_laptop):
              print("*", end="")
        print()
          
        print(f"Phone ({count_phone}): ", end="")
        for i in range(count_phone):
              print("*", end="")
        print()
          
        print(f"Tablet ({count_tablet}): ", end="")
        for i in range(count_tablet):
              print("*", end="")
        print()

    elif choose == 2:
        while True:
            print("\n=========== CÁC SẢN PHẨM HIỆN CÓ TRONG KHO =========== ")
            print("1.Laptop")
            print("2.Phone")
            print("3.Tablet")

            choose_prd = int(input("Chọn sản phẩm mà bạn muốn nhập: "))
            if(choose_prd != 1 and choose_prd != 2 and choose_prd != 3):
                 print("Lựa chọn không hợp lệ")
                 continue
            choose_quantity = int(input("Nhập số lượng muốn nhập: "))
            if(choose_quantity <= 0):
                 print("Số lượng nhập không hợp lệ!")
                 continue

            if(choose_prd == 1):
                  count_laptop += choose_quantity
                  print("Đã thêm thành công")
                  break
            elif(choose_prd == 2):
                  count_phone += choose_quantity
                  print("Đã thêm thành công")
                  break
            else:
                  count_tablet += choose_quantity
                  print("Đã thêm thành công")
                  break


    elif choose == 3:
         while True:
            print("\n=========== CÁC SẢN PHẨM HIỆN CÓ TRONG KHO =========== ")
            print("1.Laptop")
            print("2.Phone")
            print("3.Tablet")
            choose_prd = int(input("Chọn sản phẩm mà bạn muốn xuất: "))
            if(choose_prd != 1 and choose_prd != 2 and choose_prd != 3):
                 print("Lựa chọn không hợp lệ")
                 continue
            choose_quantity = int(input("Nhập số lượng muốn xuất: "))
            if choose_quantity < 0:
                 print("Không hợp lệ")
                 continue
            if(choose_prd == 1):
                 if(choose_quantity > count_laptop):
                    print("Số lượng xuất hiện tại không đủ")
                    continue
                 else:
                    count_laptop -= choose_quantity
                    print("Đã xuất thành công")
                    break

            if(choose_prd == 2):
                 if(choose_quantity > count_phone):
                    print("Số lượng xuất hiện tại không đủ")
                    continue
                 else:
                    count_phone -= choose_quantity
                    print("Đã xuất thành công")
                    break

            if(choose_prd == 3):
                 if(choose_quantity > count_tablet):
                     print("Số lượng xuất hiện tại không đủ")
                     continue
                 else:
                    count_tablet -= choose_quantity
                    print("Đã xuất thành công")
                    break 
    elif choose == 4:
        if count_laptop < 10 :
            print(f"[CẢNH BÁO].Mặt hàng laptop chỉ còn lại {count_laptop} sản phẩm")
        else:
            print(f"Toàn bộ sản phẩm đầy đủ hàng")
        if count_phone < 10:
            print(f"[CẢNH BÁO].Mặt hàng phone chỉ còn lại {count_phone} sản phẩm")
        if count_tablet < 10:
            print(f"[CẢNH BÁO].Mặt hàng phone chỉ còn lại {count_tablet} sản phẩm") 

    elif choose == 5:
        print("======= CẢM ƠN BẠN ĐÃ SỬ DỤNG DỤNG CHƯƠNG TRÌNH =======")
        break    
    else:
        print("Lựa chọn của bạn không hợp lệ!")
        
                      
                  


            
                


        

