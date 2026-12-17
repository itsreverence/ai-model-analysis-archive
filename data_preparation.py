from pathlib import Path
import pandas as pd
import numpy as np

DATA_DIR = Path(__file__).resolve().parent / "data"
LOCAL_CSV = DATA_DIR / "raw" / "data.csv"


def prepare_data():
    source = LOCAL_CSV if LOCAL_CSV.is_file() else DATA_DIR / "demo.csv"
    raw_df = pd.read_csv(source)
    PROCESSED_DATA_DIR = DATA_DIR / "processed"
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Create and save the info DataFrame with related columns
    info_df = raw_df[['id', 'name', 'release_date', 'model_creator/id', 'model_creator/name']]
    info_df.to_csv(PROCESSED_DATA_DIR / "info.csv", index=False)

    # Create and save the intelligence DataFrame with related columns
    intelligence_df = raw_df[['id', 'evaluations/artificial_analysis_intelligence_index', 'evaluations/gpqa', 'evaluations/hle', 'evaluations/lcr', 'evaluations/terminalbench_v4_0']]
    intelligence_df.to_csv(PROCESSED_DATA_DIR / "intelligence.csv", index=False)

    # Create and save the cost DataFrame with related columns
    cost_df = raw_df[['id', 'pricing/price_1m_input_tokens', 'pricing/price_1m_output_tokens']]
    cost_df.to_csv(PROCESSED_DATA_DIR / "cost.csv", index=False)

    # Create and save the speed DataFrame with related columns
    speed_df = raw_df[['id', 'median_output_tokens_per_second', 'median_time_to_first_token_seconds', 'median_time_to_first_answer_token']]
    speed_df.to_csv(PROCESSED_DATA_DIR / "speed.csv", index=False)

    # Create the cleaned info DataFrame to use for cleaning operations
    cleaned_info_df = info_df.copy()

    # Convert the release date to the proper type or NaN if it is invalid
    cleaned_info_df['release_date'] = pd.to_datetime(cleaned_info_df['release_date'], errors="coerce")

    # Remove rows with missing id, missing name, and or duplicate id
    cleaned_info_df = cleaned_info_df.dropna(subset=['id', 'name'])
    cleaned_info_df = cleaned_info_df.drop_duplicates(['id'])

    # Save the cleaned info DataFrame after cleaning operations
    cleaned_info_df.to_csv(PROCESSED_DATA_DIR / "cleaned_info.csv", index=False)

    # Create the cleaned intelligence DataFrame to use for cleaning operations
    cleaned_intelligence_df = intelligence_df.copy()

    # Convert the intelligence index score, GPQA score, HLE score, LCR score, and Terminal Bench V4 score to proper type or NaN if it is invalid
    cleaned_intelligence_df['evaluations/artificial_analysis_intelligence_index'] = pd.to_numeric(cleaned_intelligence_df['evaluations/artificial_analysis_intelligence_index'], errors="coerce")
    cleaned_intelligence_df['evaluations/gpqa'] = pd.to_numeric(cleaned_intelligence_df['evaluations/gpqa'], errors="coerce")
    cleaned_intelligence_df['evaluations/hle'] = pd.to_numeric(cleaned_intelligence_df['evaluations/hle'], errors="coerce")
    cleaned_intelligence_df['evaluations/lcr'] = pd.to_numeric(cleaned_intelligence_df['evaluations/lcr'], errors="coerce")
    cleaned_intelligence_df['evaluations/terminalbench_v4_0'] = pd.to_numeric(cleaned_intelligence_df['evaluations/terminalbench_v4_0'], errors="coerce")

    # Remove rows with missing id, missing intelligence index score, and or duplicate id
    cleaned_intelligence_df = cleaned_intelligence_df.dropna(subset=['id', 'evaluations/artificial_analysis_intelligence_index'])
    cleaned_intelligence_df = cleaned_intelligence_df.drop_duplicates(['id'])

    # Save the cleaned intelligence DataFrame after cleaning operations
    cleaned_intelligence_df.to_csv(PROCESSED_DATA_DIR / "cleaned_intelligence.csv", index=False)

    # Create the cleaned cost DataFrame to use for cleaning operations
    cleaned_cost_df = cost_df.copy()

    # Convert the input price and outprice price to proper type or NaN if it is invalid
    cleaned_cost_df['pricing/price_1m_input_tokens'] = pd.to_numeric(cleaned_cost_df['pricing/price_1m_input_tokens'], errors="coerce")
    cleaned_cost_df['pricing/price_1m_output_tokens'] = pd.to_numeric(cleaned_cost_df['pricing/price_1m_output_tokens'], errors="coerce")

    # Remove rows with missing id, missing input price, missing output price, and or duplicate id
    cleaned_cost_df = cleaned_cost_df.dropna(subset=['id', 'pricing/price_1m_input_tokens', 'pricing/price_1m_output_tokens'])
    cleaned_cost_df = cleaned_cost_df.drop_duplicates(['id'])

    # Remove rows that have an input or output price of 0.0
    cleaned_cost_df = cleaned_cost_df[cleaned_cost_df['pricing/price_1m_input_tokens'] > 0.0]
    cleaned_cost_df = cleaned_cost_df[cleaned_cost_df['pricing/price_1m_output_tokens'] > 0.0]

    # Save the cleaned cost DataFrame after cleaning operations
    cleaned_cost_df.to_csv(PROCESSED_DATA_DIR / "cleaned_cost.csv", index=False)

    # Create the cleaned speed DataFrame to use for cleaning operations
    cleaned_speed_df = speed_df.copy()

    # Convert the output speed, time to first token, and time to first answer token to proper type or NaN if it is invalid
    cleaned_speed_df['median_output_tokens_per_second'] = pd.to_numeric(cleaned_speed_df['median_output_tokens_per_second'], errors="coerce")
    cleaned_speed_df['median_time_to_first_token_seconds'] = pd.to_numeric(cleaned_speed_df['median_time_to_first_token_seconds'], errors="coerce")
    cleaned_speed_df['median_time_to_first_answer_token'] = pd.to_numeric(cleaned_speed_df['median_time_to_first_answer_token'], errors="coerce")

    # Remove rows with missing id, missing output speed, and or duplicate id
    cleaned_speed_df = cleaned_speed_df.dropna(subset=['id', 'median_output_tokens_per_second'])
    cleaned_speed_df = cleaned_speed_df.drop_duplicates(['id'])

    # Remove rows that have a median output tokens per second of 0.0
    cleaned_speed_df = cleaned_speed_df[cleaned_speed_df['median_output_tokens_per_second'] > 0.0]

    # Replace the median time to first token and median time to first answer token with NaN where it is 0.0
    cleaned_speed_df['median_time_to_first_token_seconds'] = cleaned_speed_df['median_time_to_first_token_seconds'].replace(0.0, np.nan)
    cleaned_speed_df['median_time_to_first_answer_token'] = cleaned_speed_df['median_time_to_first_answer_token'].replace(0.0, np.nan)

    # Save the cleaned speed DataFrame after cleaning operations
    cleaned_speed_df.to_csv(PROCESSED_DATA_DIR / "cleaned_speed.csv", index=False)

    # Merge the info and intelligence DataFrames then save the result
    info_intelligence_df = pd.merge(
        cleaned_info_df,
        cleaned_intelligence_df,
        on="id",
        how="inner"
    )
    info_intelligence_df.to_csv(PROCESSED_DATA_DIR / "info_intelligence.csv", index=False)

    # Merge the info and intelligence DataFrame with the cost DataFrame then save the result
    info_intelligence_cost_df = pd.merge(
        info_intelligence_df,
        cleaned_cost_df,
        on="id",
        how="inner"
    )
    info_intelligence_cost_df.to_csv(PROCESSED_DATA_DIR / "info_intelligence_cost.csv", index=False)

    # Merge the info, intelligence, and cost DataFrame with the speed DataFrame then save the result
    info_intelligence_cost_speed_df = pd.merge(
        info_intelligence_cost_df,
        cleaned_speed_df,
        on="id",
        how="inner"
    )
    info_intelligence_cost_speed_df.to_csv(PROCESSED_DATA_DIR / "info_intelligence_cost_speed.csv", index=False)

    # Rename the nested column names from the info, intelligence, cost, and speed DataFrame in the final DataFrame then save the result
    final_df = info_intelligence_cost_speed_df.rename(columns={
        "model_creator/id": "creator_id",
        "model_creator/name": "creator_name",
        "evaluations/artificial_analysis_intelligence_index": "intelligence_index_score",
        "evaluations/gpqa": "gpqa_score",
        "evaluations/hle": "hle_score",
        "evaluations/lcr": "lcr_score",
        "evaluations/terminalbench_v4_0": "terminalbench_v4_0_score",
        "pricing/price_1m_input_tokens": "price_1m_input_tokens",
        "pricing/price_1m_output_tokens": "price_1m_output_tokens"
    })
    final_df.to_csv(PROCESSED_DATA_DIR / "final.csv", index=False)
    
    return final_df
