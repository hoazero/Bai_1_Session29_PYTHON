class Product:
    def __init__(self, id , name, price,quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price 
        self.quantity_sold = quantity_sold 
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ''

    def calculate_revenue(self):
        self.total_revenue = self.price * self.quantity_sold - self.discount

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"

class ProductManager:
    def __init__(self):
        self.products = []   

    def add_product(self):
        id = input('Nhập mã sản phẩm').strip().upper()
        name = input('Nhập tên sản phẩm')
        while True:
            try:
                price = float(input('Nhập giá sản phẩm'))
                break
            except:
                print("Giá nhập không hợp lệ")
            
        quantity_sold = int(input('Nhập số lượng giá bán'))
        discount = float(input('Nhập mã giảm giá cho sản phẩm'))
        new_product = Product(id , name, price,quantity_sold, discount)
        new_product.calculate_revenue()
        new_product.classify_revenue()

        self.products.append(new_product)

    def show_all(self):
        if not self.products:
            print("Danh sách rỗng")
            return
        for item in self.products:
            print(f"{item.id:<7}|{item.name:<25}|{item.price:<18}|{item.quantity_sold:<5}|{item.discount:<18}|{item.total_revenue:<18}|{item.revenue_type}")

    def update_product(self):
        update_id = input("Nhập id cần tìm: ").strip().upper()
        for p in self.products:
            if p.id == update_id:
                while True:
                    try:
                        p.price = float(input('Nhập giá sản phẩm: '))
                        break
                    except:
                        print("Giá nhập không hợp lệ")
                    
                p.quantity_sold = int(input('Nhập số lượng giá bán: '))
                p.discount = float(input('Nhập mã giảm giá cho sản phẩm: '))
                p.calculate_revenue()
                p.classify_revenue()
                return 
        print("Không tìm thấy sản phẩm")

    def delete_product(self):
        delete_id = input("Nhập id cần xóa: ").strip().upper()
        for p in self.products:
            if p.id == delete_id:
                confirm_del = input("bạn có chắc muốn xóa(Y/N): ")
                if confirm_del == 'y' or confirm_del == 'Y':
                    self.products.remove(p)
                return 
        print("Không tìm thấy sản phẩm")

    def search_product(self):
        pass
        
manager = ProductManager()

def main():
    while True:
        print('''
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
''')
        choice = input('Nhap lua cho san pham: ').strip()
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_product()
            case "3":
                manager.update_product()
            case "4":
                manager.delete_product()
            case "7":
                print('Thoát')
                break
            case _:
                print('lỗi vui lòng nhập lại')


if __name__ == '__main__':
    main()