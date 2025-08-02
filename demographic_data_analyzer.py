import pandas as pd

def calculate_demographic_data():
    df = pd.read_csv('adult.data.csv', header=None)

    df.columns = [
        'age', 'workclass', 'fnlwgt', 'education', 'education-num',
        'marital-status', 'occupation', 'relationship', 'race', 'sex',
        'capital-gain', 'capital-loss', 'hours-per-week', 'native-country', 'salary'
    ]

    df['sex'] = df['sex'].str.strip()
    df['race'] = df['race'].str.strip()
    df['education'] = df['education'].str.strip()
    df['salary'] = df['salary'].str.strip()
    df['native-country'] = df['native-country'].str.strip()
    df['occupation'] = df['occupation'].str.strip()

    race_count = df['race'].value_counts().to_dict()

    average_age_men = float(round(df[df['sex'] == 'Male']['age'].mean(), 1))

    bachelors_count = df[df['education'] == 'Bachelors'].shape[0]
    total_count = df.shape[0]
    percentage_bachelors = round((bachelors_count / total_count) * 100, 1)

    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education_rich = df[higher_education & (df['salary'] == '>50K')]
    percentage_higher_education_rich = float(round((higher_education_rich.shape[0] / higher_education.sum()) * 100, 1))

    lower_education = ~higher_education
    lower_education_rich = df[lower_education & (df['salary'] == '>50K')]
    percentage_lower_education_rich = float(round((lower_education_rich.shape[0] / lower_education.sum()) * 100, 1))

    min_work_hours = df['hours-per-week'].min()

    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_min_workers = num_min_workers[num_min_workers['salary'] == '>50K']
    rich_percentage = 0.0
    if num_min_workers.shape[0] > 0:
        rich_percentage = float(round((rich_min_workers.shape[0] / num_min_workers.shape[0]) * 100, 1))

    country_counts = df['native-country'].value_counts()
    rich_country_counts = df[df['salary'] == '>50K']['native-country'].value_counts()
    highest_earning_country = None
    highest_earning_country_percentage = 0.0
    for country in country_counts.index:
        if country in rich_country_counts:
            percentage = (rich_country_counts[country] / country_counts[country]) * 100
            if percentage > highest_earning_country_percentage:
                highest_earning_country_percentage = percentage
                highest_earning_country = country
    highest_earning_country_percentage = round(highest_earning_country_percentage, 1)

    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = None
    if not india_rich.empty:
        top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'percentage_higher_education_rich': percentage_higher_education_rich,
        'percentage_lower_education_rich': percentage_lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
