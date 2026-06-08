atm_vault_balance = 50000000  # Lượng tiền mặt trong máy ATM (50 triệu)
user_account_balance = 10000000  # Số dư tài khoản người dùng (10 triệu)

def get_validated_input(prompt: str, is_withdrawal: bool = False) -> int:
    """Yêu cầu người dùng nhập số tiền, tự động bắt lỗi chữ, số âm và bội số của 50k nếu cần.

    Args:
        prompt (str): Câu thông báo hiển thị cho người dùng nhập.
        is_withdrawal (bool): Nếu True, kích hoạt kiểm tra bẫy bội số của 50,000.

    Returns:
        int: Số tiền hợp lệ lớn hơn 0.
    """
    while True:
        try:
            amount = int(input(prompt))

            if amount <= 0:
                print("Lỗi: Số tiền không hợp lệ.")
                continue

            if is_withdrawal and (amount % 50000 != 0):
                print("Lỗi: Số tiền rút phải là bội số của 50,000 VND.")
                continue

            return amount

        except ValueError:
            print("Lỗi: Sai kiểu dữ liệu. Vui lòng nhập một số nguyên hợp lệ.")

def display_balances() -> None:
    """Hiển thị số dư tài khoản của người dùng và số tiền mặt trong máy (Debug)."""
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount: int) -> bool:
    """Xử lý nạp tiền vào tài khoản và cập nhật khay tiền mặt của ATM.

    Args:
        amount (int): Số tiền khách hàng muốn nạp.

    Returns:
        bool: True nếu giao dịch thành công.
    """
    global user_account_balance, atm_vault_balance

    user_account_balance += amount
    atm_vault_balance += amount

    print("Giao dịch thành công!")
    print(f"Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True


def check_withdrawal_rules(amount: int) -> str:
    """Kiểm tra các quy tắc và điều kiện rút tiền trước khi thực hiện giao dịch.

    Args:
        amount (int): Số tiền khách hàng mong muốn rút.

    Returns:
        str: Trạng thái kiểm tra ("OK", "ATM_OUT_OF_CASH", hoặc "INSUFFICIENT_FUNDS").
    """
    fee = 1100  # Biến cục bộ: Phí rút tiền cố định
    total_deduction = amount + fee

    # Điều kiện 1: Kiểm tra lượng tiền mặt vật lý trong cây ATM
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"

    # Điều kiện 2: Kiểm tra số dư tài khoản của khách (bao gồm cả phí)
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"

    return "OK"


def execute_withdrawal(total_deduction: int, amount_to_dispense: int) -> None:
    """Thực hiện trừ tiền vào các biến toàn cục và in hóa đơn cho khách hàng.

    Args:
        total_deduction (int): Tổng số tiền bị trừ ở tài khoản (gồm cả phí).
        amount_to_dispense (int): Số tiền mặt máy nhả ra cho khách.
    """
    global user_account_balance, atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {1100:,} VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()

        if choice == "1":
            display_balances()

        elif choice == "2":
            print("--- NẠP TIỀN ---")
            # Sử dụng hàm validate dùng chung (không check bội số 50k khi nạp)
            amount = get_validated_input("Nhập số tiền muốn nạp: ", is_withdrawal=False)
            deposit_money(amount)

        elif choice == "3":
            print("--- RÚT TIỀN ---")
            # Sử dụng hàm validate dùng chung (có bật check bội số 50k)
            amount = get_validated_input("Nhập số tiền cần rút: ", is_withdrawal=True)

            # Gọi hàm kiểm tra luật
            status = check_withdrawal_rules(amount)

            if status == "ATM_OUT_OF_CASH":
                print(
                    "Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ."
                )
            elif status == "INSUFFICIENT_FUNDS":
                print(
                    "Giao dịch thất bại: Số dư tài khoản của bạn không đủ (bao gồm cả phí 1,100 VND)."
                )
            elif status == "OK":
                fee = 1100
                execute_withdrawal(total_deduction=amount + fee, amount_to_dispense=amount)

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ! Hẹn gặp lại.")
            break

        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 4.")

# Kích hoạt chương trình
if __name__ == "__main__":
    main()