import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from data_processing import load_data, clean_data, summarize_by_group

FIGURES_DIR = Path("figures")
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def plot_height_over_time(summary_df):
    """رسم تطور متوسط طول الشتلات عبر الأيام لكل مجموعة."""
    plt.figure(figsize=(8, 5))
    sns.lineplot(
        data=summary_df,
        x="day",
        y="mean_height_cm",
        hue="group",
        marker="o",
    )
    plt.title("Evolution of Bean Seedling Height by Irrigation Group")
    plt.xlabel("Day")
    plt.ylabel("Mean Height (cm)")
    plt.legend(title="Group (A: Normal, B: Over, C: None)")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "height_evolution.png", dpi=150)
    plt.close()


def plot_leaves_comparison(summary_df):
    """مقارنة متوسط عدد الأوراق بين المجموعات."""
    plt.figure(figsize=(8, 5))
    sns.barplot(data=summary_df, x="day", y="mean_leaves", hue="group")
    plt.title("Mean Number of Leaves by Group and Day")
    plt.xlabel("Day")
    plt.ylabel("Mean Number of Leaves")
    plt.legend(title="Group")
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "leaves_comparison.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    growth_df, _ = load_data()
    clean_df = clean_data(growth_df)
    summary_df = summarize_by_group(clean_df)
    plot_height_over_time(summary_df)
    plot_leaves_comparison(summary_df)
    print("تم حفظ الرسومات البيانية بنجاح داخل مجلد figures/.")
