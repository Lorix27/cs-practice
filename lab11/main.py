import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]


def draw_library(ax):
    ax.plot(days, visitors, marker="o")
    ax.set(title="Посещения библиотеки за неделю",
           xlabel="День недели", ylabel="Посетители, чел.")
    ax.grid(True)


def draw_courses(ax):
    bars = ax.bar(courses, students)
    ax.bar_label(bars)
    ax.set(title="Запись на факультативы",
           xlabel="Факультатив", ylabel="Студенты, чел.", ylim=(0, 40))


def save(fig, name):
    fig.tight_layout()
    fig.savefig(charts / name)
    plt.close(fig)


# 1
fig, ax = plt.subplots()
draw_library(ax)
save(fig, "01_library.png")

# 2
fig, ax = plt.subplots()
draw_courses(ax)
save(fig, "02_courses.png")

# 3
fig, ax = plt.subplots()
ax.hist(travel_minutes, bins=6, edgecolor="black")
ax.set(title="Время на дорогу до университета",
       xlabel="Время, мин", ylabel="Число студентов")
ax.grid(axis="y")
save(fig, "03_travel_time.png")

# 4
fig, ax = plt.subplots()
ax.scatter(study_hours, test_score, s=70, alpha=0.7)
ax.set(title="Подготовка и результат теста",
       xlabel="Подготовка, часы", ylabel="Баллы")
save(fig, "04_study_score.png")

# 5
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
draw_library(axes[0])
draw_courses(axes[1])
fig.suptitle("Данные студенческого кампуса")
save(fig, "05_two_panels.png")