
import streamlit as st
import pandas as pd
from streamlit_option_menu import option_menu
import sqlite3
import mysql.connector
import datetime 

# --- CONNECTION CODE HERE ---

conn = mysql.connector.connect(
    host="localhost",        # your host (e.g., localhost or IP)
   user="root",             # your MySQL username
    password="Richa@123",# your MySQL password
    database = "global_education_analysis" 
)

cursor = conn.cursor()

with st.sidebar:
    selected = option_menu(
        menu_title="Global Education Analysis", 
        options=["SQL Query Executor", "EDA Visualizations", "Country Profile Page"],
        icons=["database", "bar-chart-line", "globe"], 
        menu_icon="cast", 
        default_index=0
    )
if selected == "SQL Query Executor":
    option = st.selectbox(
        "📌 Select a query",
        ("Select a query",
         "Get top 5 countries with highest adult literacy in 2020",
         "Find countries where female youth literacy < 80%",
         "Average adult literacy per continent (owid region)",
         "Countries with illiteracy % > 20% in 2000",
         "Trend of illiteracy % for India (2000–2020)",
         "Top 10 countries with largest illiterate population in the last year",
         "Find countries with avg_years_schooling > 7 and gdp_per_capita < 5000",
         "Rank countries by GDP per schooling for the year 2020",
         "Find global average schooling years per year",
         "List top 10 countries in 2020 with highest GDP per capita but lowest average years of schooling(less than 6)",
         "Show countries where the illiterate population is high despite having more than 10 average years of schooling",
         "Compare literacy rates and GDP per capita growth for a selected country over the last 20 years. (country of your choice)",
         "Show the difference between youth literacy male and female rates for countries with GDP per capita above $30,000 in 2020")
    )
# Button to execute
    if st.button("Run Query"):
        if option == "Select a query":
            st.warning("Please select a specific query first.")
    
    # ----------------------------------------------------------------------------------
        elif option == "Get top 5 countries with highest adult literacy in 2020":
            st.write(f"**Executing:** {option}")
            df = pd.read_sql("""
                SELECT 
                entity AS country, 
                adult_literacy_both AS literacy_rate 
                FROM literacy_rates 
                WHERE year = 2020
                AND code IS NOT NULL AND code != 'NAN' AND code NOT LIKE 'WB_%' AND code NOT LIKE 'OWID_%'
                ORDER BY adult_literacy_both DESC 
                LIMIT 5
            """, con=conn)
            st.dataframe(df, use_container_width=True)
        
            st.subheader(":material/bar_chart: literacy Snapshot (Year 2020) ")
            st.bar_chart(data=df, x="country", y="literacy_rate", color="#2E7D32")
            st.success("Query executed successfully!")
            
    # ----------------------------------------------------------------------------------       
        elif option == "Find countries where female youth literacy < 80%":
            st.write(f"**Executing:** {option}")
            df = pd.read_sql("""
                SELECT 
                entity AS country,
                AVG(youth_literacy_female) AS female_youth_literacy
                FROM literacy_rates
                WHERE youth_literacy_female < 80
              AND code IS NOT NULL 
              AND code != 'NAN'
              AND code NOT LIKE 'WB_%'
              AND code NOT LIKE 'OWID_%'
            GROUP BY entity
            ORDER BY female_youth_literacy ASC
            """, con=conn)
        
            st.dataframe(df, use_container_width=True)
        
            st.subheader(":material/bar_chart: Visual Representation")
            st.bar_chart(
                data=df,
                x="country",
                y="female_youth_literacy",
                color="#C62828"  # Warning red for low literacy rates
            )
            st.success("Query executed successfully!")

    # ----------------------------------------------------------------------------------      
        elif option == "Average adult literacy per continent (owid region)":
            st.write(f"**Executing:** {option}")
            df = pd.read_sql("""
                SELECT 
                AVG(adult_literacy_both) AS avg_adult_literacy, 
                owid_region AS continent 
                FROM literacy_rates
                WHERE owid_region IS NOT NULL AND owid_region != 'Unknown'
                GROUP BY owid_region
                """, con=conn)
        
            st.dataframe(df, use_container_width=True)
        
            st.subheader(":material/bar_chart: Visual Representation")
            st.bar_chart(
                data=df,
                x="continent",
                y="avg_adult_literacy",
                color="#1565C0"  # Warning red for low literacy rates
            )
            st.success("Query executed successfully!")
#################################################################################################################
        elif option == "Countries with illiteracy % > 20% in 2000":
            st.write(f"**Executing:** {option}")
            df = pd.read_sql("""
                SELECT 
                entity AS country,
                year,
                illiteracy_pct AS illiteracy_rate
                FROM illiteracy_population             
                WHERE illiteracy_pct > 20 
                AND year = 2000
                AND code IS NOT NULL 
                AND code != 'NAN'
               AND code NOT LIKE 'WB_%'
               AND code NOT LIKE 'OWID_%'
              ORDER BY illiteracy_pct DESC
            """, con=conn)
            st.dataframe(df, use_container_width=True)
            st.subheader(":material/bar_chart: Illiteracy Snapshot (Year 2000)")
            st.bar_chart(data=df, x="country", y="illiteracy_rate", color="#FF9800")
            st.success("Query executed successfully!")

    # ----------------------------------------------------------------------------------
      
        elif option == "Trend of illiteracy % for India (2000–2020)":
            st.write(f"**Executing:** {option}")
            df = pd.read_sql("""
                SELECT year, illiteracy_pct FROM illiteracy_population
                WHERE entity = 'India' 
                AND year BETWEEN 2000 AND 2020
                ORDER BY year ASC
                """, con=conn)
        
            st.dataframe(df, use_container_width=True)
        
            st.subheader(":material/show_chart: Visual Representation")
            st.line_chart(
                data=df,
                x="year",
                y="illiteracy_pct",
                color="#FF9800"  # Warning red for low literacy rates
            )
            st.success("Query executed successfully!")
    #############################################################################################################
        elif option == "Top 10 countries with largest illiterate population in the last year":
            st.write(f"**Executing:** {option}")
            df = pd.read_sql("""
                SELECT 
                entity AS country, 
                illiteracy_pct AS highest_illiteracy_rate
                FROM illiteracy_population
                WHERE year = 2023
                AND code IS NOT NULL AND code != 'NAN' AND code NOT LIKE 'WB_%' AND code NOT LIKE 'OWID_%'
                ORDER BY illiteracy_pct DESC
                LIMIT 10
                """, con=conn)
            st.dataframe(df, use_container_width=True)
            st.subheader(":material/bar_chart: Visual Representation")
            st.bar_chart(data=df, x="country", y="highest_illiteracy_rate", color="#AD1457")
            st.success("Query executed successfully!")

    # ----------------------------------------------------------------------------------
        elif option == "Find countries with avg_years_schooling > 7 and gdp_per_capita < 5000":
            df = pd.read_sql("""select DISTINCT entity as country , avg_years_education
                            from gdp_schooling
                            where avg_years_education > 7
                            AND gdp_per_capita < 5000
                            AND code IS NOT NULL 
                            AND code != 'NAN'
                            AND code NOT LIKE 'WB_%'
                            AND code NOT LIKE 'OWID_%'
                            order by avg_years_education DESC""", con=conn)
            st.dataframe(df, use_container_width=True)
            st.subheader(":material/bar_chart: Visual Representation (Education Years)")
            st.bar_chart(
                data=df,
                x="country",                # Horizontal Axis
                y="avg_years_education",    # Vertical Axis 
                color="#00838F"             # Clean analytic dark teal color
            )
            st.success("Query executed successfully!")

    # ----------------------------------------------------------------------------------
        elif option == "Rank countries by GDP per schooling for the year 2020":
            st.write(f"**Executing:** {option}")
            # FIXED: Removed spacing over-indentation and repaired inner SQL comment tags
            df = pd.read_sql("""
                SELECT 
                entity AS country,
                gdp_per_schooling_year 
                FROM gdp_schooling
                WHERE year = 2020
              AND code IS NOT NULL 
              AND code != 'NAN'
              AND code NOT LIKE 'WB_%'
              AND code NOT LIKE 'OWID_%'
                ORDER BY gdp_per_schooling_year DESC
            """, con=conn)
            st.dataframe(df, use_container_width=True)
            st.subheader(":material/bar_chart: Visual Representation (Year 2020)")
            st.bar_chart(data=df, x="country", y="gdp_per_schooling_year", color="#1A237E")
            st.success("Query executed successfully!")
        ################################################################################
        elif option == "Find global average schooling years per year":
            df = pd.read_sql("""
                SELECT 
                year,
                AVG(gdp_per_schooling_year) AS avg_global_efficiency
                FROM gdp_schooling
                 WHERE code IS NOT NULL 
                AND code != 'NAN'
                AND code NOT LIKE 'WB_%'
                AND code NOT LIKE 'OWID_%'
                GROUP BY year
                ORDER BY year ASC """, con=conn)
            st.dataframe(df, use_container_width=True)
            st.subheader(":material/show_chart: Global Efficiency Trend Over Time")
            st.line_chart(
                data=df, 
                x="year",                   # Horizontal Axis (Chronological Timeline)
                y="avg_global_efficiency",  # Vertical Axis (Computed Metric Averages)
                color="#1A237E"             # Deep midnight navy line theme
            )
            st.success("Query executed successfully!")
        ################################################################################
        elif option == "List top 10 countries in 2020 with highest GDP per capita but lowest average years of schooling(less than 6)":
            df = pd.read_sql("""SELECT 
                          entity AS country,
                         gdp_per_capita,
                         avg_years_education
                         FROM gdp_schooling
                         WHERE year = 2020
                         AND avg_years_education < 6   
                         AND code IS NOT NULL 
                        AND code != 'NAN'
                        AND code NOT LIKE 'WB_%'
                        AND code NOT LIKE 'OWID_%'
                        ORDER BY gdp_per_capita DESC
                        LIMIT 10""", con=conn)
            st.dataframe(df, use_container_width=True)
        
            # --- ADDED CHART PART HERE ---
            st.subheader(":material/bar_chart: Visual Representation (GDP Per Capita)")
            st.bar_chart(
                data=df,
                x="country",             # Horizontal Axis (Matches entity AS country)
                y="gdp_per_capita",      # Vertical Axis (Matches your numeric GDP column)
                color="#2E7D32"          # Premium deep green theme for wealth data
            )
        # ------------------------------
        
            st.success("Query executed successfully!")
        ################################################################################
        elif option == "Show countries where the illiterate population is high despite having more than 10 average years of schooling":
            df = pd.read_sql("""
                SELECT 
                i.entity AS country,
                i.year,
                i.illiteracy_pct AS illiteracy_rate,
                g.avg_years_education
                FROM illiteracy_population i
                INNER JOIN gdp_schooling g 
                ON i.entity = g.entity 
                AND i.year = g.year
                WHERE g.avg_years_education > 10
                AND i.code IS NOT NULL 
                AND i.code != 'NAN'
                AND i.code NOT LIKE 'WB_%'
                AND i.code NOT LIKE 'OWID_%'
               ORDER BY i.illiteracy_pct DESC
            """, con=conn)
            st.dataframe(df, use_container_width=True)
        
            # --- ADDED CHART PART HERE ---
            st.subheader(":material/bar_chart: Visual Representation (Illiteracy Rate)")
            st.bar_chart(
                data=df,
                x="country",            # Horizontal Axis
                y="illiteracy_rate",    # Vertical Axis (Values to plot)
                color="#D84315"         # Strong contrasting burnt orange to flag high illiteracy rates
            )
            # ------------------------------
        
            st.success("Query executed successfully!")
        ################################################################################
        elif option == "Compare literacy rates and GDP per capita growth for a selected country over the last 20 years. (country of your choice)":
            df = pd.read_sql("""
                SELECT 
                l.year,
                l.adult_literacy_both AS adult_literacy_rate,
                l.literacy_growth_rate,
                g.gdp_per_capita
                FROM literacy_rates l
                INNER JOIN gdp_schooling g 
                ON l.entity = g.entity 
                AND l.year = g.year
                WHERE l.entity = 'India'
                AND l.year BETWEEN 2000 AND 2020
                ORDER BY l.year ASC
            """, con=conn)
            st.dataframe(df, use_container_width=True)
        
            # --- ADDED CHART PART HERE ---
            # 1. Charting the economic trend over time
            st.subheader(":material/show_chart: GDP Per Capita Growth Trend")
            st.line_chart(
                data=df,
                x="year",
                y="gdp_per_capita",
                color="#0288D1"  # Economic growth blue line
            )
        
            # 2. Charting the literacy rate trend over time
            st.subheader(":material/show_chart: Adult Literacy Rate Progression")
            st.line_chart(
                data=df,
                x="year",
                y="adult_literacy_rate",
                color="#4CAF50"  # Literacy progression green line
            )
            # ------------------------------
        
            st.success("Query executed successfully and trend lines plotted!")
        ################################################################################
        elif option == "Show the difference between youth literacy male and female rates for countries with GDP per capita above $30,000 in 2020":
            df = pd.read_sql("""
                SELECT 
                l.entity AS country,
                g.gdp_per_capita,
                l.youth_literacy_male,
                l.youth_literacy_female,
                l.literacy_gender_gap AS male_female_difference -- Uses your saved calculation column
                FROM literacy_rates l
                INNER JOIN gdp_schooling g 
                ON l.entity = g.entity 
               AND l.year = g.year
                WHERE l.year = 2020
              AND g.gdp_per_capita > 30000
              -- Exclude macro-regions
              AND l.code IS NOT NULL 
              AND l.code != 'NAN'
              AND l.code NOT LIKE 'WB_%'
              AND l.code NOT LIKE 'OWID_%'
             ORDER BY g.gdp_per_capita DESC
            """, con=conn)
            st.dataframe(df, use_container_width=True)
        
            # --- ADDED CHART PART HERE ---
            st.subheader(":material/bar_chart: Visual Representation (Gender Literacy Gap)")
            st.bar_chart(
                data=df,
                x="country",                   # Horizontal Axis
                y="male_female_difference",     # Vertical Axis (Plots the gap calculation)
                color="#5E35B1"                 # Elegant deep purple theme for demographic metrics
            )
            # ------------------------------
        
            st.success("Query executed successfully!")
        ################################################################################
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================================
# 1. DATABASE/DATA INITIALIZATION & MERGING PIPELINE
# =====================================================================

# Fetching your 3 clean dataframes from your source (MySQL or CSV files)
try:
    # 1. Fetch data from database (Keep queries as they are)
    df_illiteracy = pd.read_sql("SELECT entity, year, code, illiteracy_rate, literacy_rate, illiteracy_pct FROM illiteracy_population", con=conn)

    # REMOVE duplicate 'code' and 'owid_region' from this selection if they exist in the next table
    df_schooling = pd.read_sql("SELECT entity, year, gdp_per_capita, avg_years_education, population_historical, gdp_per_schooling_year, education_index FROM gdp_schooling", con=conn)

    # REMOVE duplicate 'code' from here, but KEEP 'owid_region' as your main regional column
    df_literacy = pd.read_sql("SELECT entity, year, adult_literacy_both, youth_literacy_male, youth_literacy_female, owid_region, literacy_gender_gap, youth_literacy_average, literacy_growth_rate FROM literacy_rates", con=conn)

    # 2. Clean Merging Pipeline
    # Merge Table 1 and Table 2 (Shared keys: entity, year)
    df_merged_step1 = pd.merge(df_illiteracy, df_schooling, on=['entity', 'year'], how='inner')

    # Merge with Table 3 (Now owid_region stays exactly as 'owid_region' without suffixes!)
    df_master = pd.merge(df_merged_step1, df_literacy, on=['entity', 'year'], how='inner')
except Exception as e:
    st.error(f"Failed to compile the Master DataFrame: {e}")
    df_master = pd.DataFrame() # Fallback to prevent app crash

import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

# Set global aesthetics for professional charts (Place at the top of your file)
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 10, 'axes.labelsize': 11, 'axes.titlesize': 12})

# Combined clean check using the 'option' variable name
if selected == "EDA Visualizations":
    st.title("📊 Exploratory Data Analysis Dashboard")
    
    # Create the two core layout columns
    col1, col2 = st.columns(2)
    
    # =====================================================================
    # COLUMN 1: UNIVARIATE ANALYSIS
    # =====================================================================
    with col1:
        st.header("1. Univariate Analysis")
        st.caption("Individual Variable Distributions")
        
        # Plot 1: Distribution of Adult Literacy Rate
        fig_u1, ax_u1 = plt.subplots(figsize=(6, 4))
        sns.histplot(data=df_master, x='adult_literacy_both', kde=True, color='skyblue', bins=20, ax=ax_u1)
        ax_u1.set_title('Global Adult Literacy Spread')
        ax_u1.set_xlabel('Adult Literacy Rate (%)')
        ax_u1.set_ylabel('Count of Records')
        st.pyplot(fig_u1)
        plt.close(fig_u1)
        # Plot 2: Distribution of GDP Per Capita (Checking for Outliers)
        fig_u2, ax_u2 = plt.subplots(figsize=(6, 4))
        sns.boxplot(data=df_master, y='gdp_per_capita', color='lightgreen', ax=ax_u2)
        ax_u2.set_title('GDP Per Capita Spread & Outliers')
        ax_u2.set_ylabel('GDP per Capita ($)')
        st.pyplot(fig_u2)
        plt.close(fig_u2)
        
        # Plot 3: Distribution of Engineered Education Index
        fig_u3, ax_u3 = plt.subplots(figsize=(6, 4))
        sns.kdeplot(data=df_master, x='education_index', fill=True, color='purple', ax=ax_u3)
        ax_u3.set_title('Engineered Education Index Density')
        ax_u3.set_xlabel('Education Index Score')
        ax_u3.set_ylabel('Density')
        st.pyplot(fig_u3)
        plt.close(fig_u3)

    # =====================================================================
    # COLUMN 2: BIVARIATE ANALYSIS
    # =====================================================================
    with col2:
        st.header("2. Bivariate Analysis")
        st.caption("Cross-Variable Relationships & Use Cases")
        
        # Plot 1: Economic Return on Schooling Duration
        fig_b1, ax_b1 = plt.subplots(figsize=(6, 4))
        sns.scatterplot(
            data=df_master, 
            x='avg_years_education', 
            y='gdp_per_capita', 
            hue='owid_region', 
            alpha=0.75, 
            palette='Set2',
            ax=ax_b1
        )
        ax_b1.set_title('GDP vs. Average Schooling Years')
        ax_b1.set_xlabel('Average Years of Education')
        ax_b1.set_ylabel('GDP per Capita ($)')
        ax_b1.legend(title='Region', fontsize=8, title_fontsize=9)
        st.pyplot(fig_b1)
        plt.close(fig_b1)
        
        # Plot 2: Gender Disparity Trajectory Over Time
        fig_b2, ax_b2 = plt.subplots(figsize=(6, 4))
        sns.lineplot(
            data=df_master, 
            x='year', 
            y='literacy_gender_gap', 
            hue='owid_region', 
            marker='o', 
            errorbar=None,
            palette='Dark2',
            ax=ax_b2
        )
        ax_b2.set_title('Youth Literacy Gender Gap Over Time')
        ax_b2.set_xlabel('Year')
        ax_b2.set_ylabel('Gap (Male % minus Female %)')
        ax_b2.legend(title='Region', fontsize=8, title_fontsize=9)
        st.pyplot(fig_b2)
        plt.close(fig_b2)
        
        # Plot 3: Statistical Correlation Heatmap
        fig_b3, ax_b3 = plt.subplots(figsize=(6, 4.3))
        target_metrics = [
            'adult_literacy_both', 'youth_literacy_average', 'gdp_per_capita', 
            'avg_years_education', 'literacy_gender_gap', 'education_index', 'illiteracy_pct'
        ]
        correlation_matrix = df_master[target_metrics].corr()
        
        sns.heatmap(
            correlation_matrix, 
            annot=True, 
            cmap='coolwarm', 
            fmt=".2f", 
            linewidths=0.5, 
            vmin=-1, 
            vmax=1,
            ax=ax_b3,
            cbar=False,          # Tucked away color bar to keep narrow layouts clean
            annot_kws={"size": 8} # Shrunk annotations slightly for narrow web viewports
        )
        ax_b3.set_title('Human Development & Economic Indicators')
        st.pyplot(fig_b3)
        plt.close(fig_b3)

    st.success("All analytical plots updated successfully!")
    ##########################################################################################################################
if selected == "Country Profile Page":
    st.title("🗺️ Individual Country Profile Dashboard")
    st.write("Select a specific country to view human development, literacy, and economic trajectories over time.")

    # Check if df_master is loaded and not empty
    if 'df_master' in locals() and not df_master.empty:
        
        # 1. FIXED: Changed 'country' to 'entity' to match your MySQL database columns
        country_list = sorted(df_master['entity'].unique())
        
        # 2. Dropdown menu selector
        selected_country = st.selectbox("🔍 Choose a Country/Region:", country_list)
        
        # 3. FIXED: Filter the master dataframe using the 'entity' column
        country_df = df_master[df_master['entity'] == selected_country].sort_values(by='year')
        
        if country_df.empty:
            st.warning(f"No historical data available for {selected_country}.")
        else:
            # 4. Display high-level metric cards for the most recent year available
            latest_year_data = country_df.iloc[-1]
            st.subheader(f"Snapshot Performance Indicators ({latest_year_data['year']})")
            
            m1, m2, m3 = st.columns(3)
            with m1:
                gdp_val = f"${latest_year_data['gdp_per_capita']:,.0f}" if 'gdp_per_capita' in country_df.columns else "N/A"
                st.metric(label="GDP per Capita", value=gdp_val)
            with m2:
                school_val = f"{latest_year_data['avg_years_education']:.1f} Yrs" if 'avg_years_education' in country_df.columns else "N/A"
                st.metric(label="Avg Schooling Duration", value=school_val)
            with m3:
                lit_val = f"{latest_year_data['adult_literacy_both']:.1f}%" if 'adult_literacy_both' in country_df.columns else "N/A"
                st.metric(label="Adult Literacy Rate", value=lit_val)
                
            st.markdown("---")
            st.subheader("📈 Historical Trends Over Time")
            
            # 5. Create two layout columns for your trends
            graph_col1, graph_col2 = st.columns(2)
            
            with graph_col1:
                st.write("**Education vs. Illiteracy Index**")
                # Build list of available columns to safely plot without errors
                y_cols_1 = [col for col in ["avg_years_education", "illiteracy_pct"] if col in country_df.columns]
                if y_cols_1:
                    st.line_chart(data=country_df, x="year", y=y_cols_1)
                
            with graph_col2:
                st.write("**Economic Growth vs. Gender Gap**")
                y_cols_2 = [col for col in ["gdp_per_capita", "literacy_gender_gap"] if col in country_df.columns]
                if y_cols_2:
                    st.line_chart(data=country_df, x="year", y=y_cols_2)
                else:
                    st.info("Required metrics are not available for this country profile.")
            
            # 6. Show raw table breakdown
            with st.expander(f"📋 View complete historical record table for {selected_country}"):
                st.dataframe(country_df, use_container_width=True)
                
    else:
        st.error("The master dataset is empty or not loaded.")