# ==============================
# IMPORT THƯ VIỆN
# ==============================
import pandas as pd
import matplotlib.pyplot as plt

# ==============================
# BƯỚC 1: ĐỌC DỮ LIỆU
# ==============================
df = pd.read_csv("data/students_cleaned_final.csv")

print("=== SHAPE ===")
print(df.shape)

print("\n=== INFO ===")
print(df.info())

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== DESCRIBE ===")
print(df.describe())

# ==============================
# BƯỚC 2: CLEAN DATA
# ==============================

# Xóa dữ liệu trùng
df = df.drop_duplicates()

# Điền dữ liệu thiếu
df['Score'] = df['Score'].fillna(df['Score'].mean())
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['City'] = df['City'].fillna("Unknown")

# Tính lại Total
df['Total'] = df['Score'] + df['Bonus']

# Tạo Grade
def grade(x):
    if x >= 9:
        return 'A'
    elif x >= 7:
        return 'B'
    elif x >= 5:
        return 'C'
    else:
        return 'D'

df['Grade'] = df['Total'].apply(grade)

print("\n=== DATA SAU KHI CLEAN ===")
print(df.head())

# ==============================
# BƯỚC 3: PHÂN TÍCH TỔNG QUAN
# ==============================

# Số lượng theo City
city_counts = df['City'].value_counts()

plt.figure()
city_counts.plot(kind='bar')
plt.title("Số sinh viên theo thành phố")
plt.xlabel("City")
plt.ylabel("Số lượng")
plt.tight_layout()
plt.show()

# Số lượng theo Class
class_counts = df['Class'].value_counts()

plt.figure()
class_counts.plot(kind='bar')
plt.title("Số sinh viên theo lớp")
plt.xlabel("Class")
plt.ylabel("Số lượng")
plt.tight_layout()
plt.show()

# ==============================
# BƯỚC 4: PHÂN TÍCH ĐIỂM
# ==============================

plt.figure()
plt.hist(df['Score'], bins=10)
plt.title("Phân bố điểm Score")
plt.xlabel("Score")
plt.ylabel("Tần suất")
plt.tight_layout()
plt.show()

# ==============================
# BƯỚC 5: SO SÁNH NHÓM
# ==============================

# Mean Score theo City
mean_score_city = df.groupby('City')['Score'].mean()

plt.figure()
mean_score_city.plot(kind='bar')
plt.title("Điểm trung bình theo City")
plt.xlabel("City")
plt.ylabel("Mean Score")
plt.tight_layout()
plt.show()

# Mean Total theo Class
mean_total_class = df.groupby('Class')['Total'].mean()

plt.figure()
mean_total_class.plot(kind='bar')
plt.title("Total trung bình theo Class")
plt.xlabel("Class")
plt.ylabel("Mean Total")
plt.tight_layout()
plt.show()

# ==============================
# BƯỚC 6: PHÂN TÍCH MỐI QUAN HỆ
# ==============================

plt.figure()
plt.scatter(df['Age'], df['Score'])
plt.title("Age vs Score")
plt.xlabel("Age")
plt.ylabel("Score")
plt.tight_layout()
plt.show()

# ==============================
# BƯỚC 7: PHÂN TÍCH HỌC LỰC
# ==============================

grade_counts = df['Grade'].value_counts()

plt.figure()
grade_counts.plot(kind='bar')
plt.title("Phân bố học lực")
plt.xlabel("Grade")
plt.ylabel("Số lượng")
plt.tight_layout()
plt.show()

# ==============================
# BƯỚC 8: NÂNG CAO
# ==============================

# Boxplot Score theo City
plt.figure()
df.boxplot(column='Score', by='City')
plt.title("Boxplot Score theo City")
plt.xlabel("City")
plt.ylabel("Score")
plt.suptitle("")
plt.tight_layout()
plt.show()

# Correlation
print("\n=== CORRELATION ===")
print(df[['Age', 'Score', 'Bonus', 'Total']].corr())

# Top 5 sinh viên
top5 = df.sort_values(by='Total', ascending=False).head(5)
print("\n=== TOP 5 SINH VIÊN ===")
print(top5[['Name', 'Total']])