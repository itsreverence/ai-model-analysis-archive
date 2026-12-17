from pathlib import Path
import altair as alt

# Set chart output directory
SCRIPT_DIR = Path(__file__).resolve().parent
CHART_OUTPUT_DIR = SCRIPT_DIR / "outputs"

alt.theme.enable('googlecharts')

def intelligence_vs_speed(data):
    # Calculate the speed range for the log axis with padding
    min_speed = data["median_output_tokens_per_second"].min()
    if min_speed - (min_speed * .10) > 0:
        min_range = min_speed - (min_speed * .10)
    elif min_speed - (min_speed * .05) > 0:
        min_range = min_speed - (min_speed * .05)
    else:
        min_range = min_speed
    max_speed = data["median_output_tokens_per_second"].max()
    max_range = round(max_speed + (max_speed * .10))

    # Set creator options and get the creator count
    creator_count = len(data["creator_name"].unique().tolist())
    creator_options = ["All"] + data["creator_name"].unique().tolist()

    # Create the creator selection parameter
    creator_select = alt.param(
        name="creator_pick",
        value="All",
        bind=alt.binding_select(options=creator_options, name="Creator: ")
    )

    # Calculate the minimum and maximum intelligence index scores
    min_intelligence = data["intelligence_index_score"].min()
    max_intelligence = data["intelligence_index_score"].max()

    # Create the intelligence slider parameter
    intelligence_slider = alt.param(name="intelligence_min", value=min_intelligence, bind=alt.binding_range(min=min_intelligence, max=max_intelligence, step=1.0, name="Minimum score: "))

    # Create the intelligence vs. speed chart
    intelligence_vs_speed_chart = (
        # Set the dataset, width, height, and title for the chart
        alt.Chart(data, width=950, height=370, title="Intelligence vs. Speed")
        # Add the creator selector and the intelligence slider
        .add_params(creator_select, intelligence_slider)
        # Filter the creator and intelligence based on user selection
        .transform_filter(
            "((creator_pick == 'All') || (datum.creator_name == creator_pick)) && "
            "(datum.intelligence_index_score >= intelligence_min)"
        )
        # Utilize circles for the marker for a scatter chart
        .mark_circle()
        .encode(
            # Set the x axis value, title, scale, and range
            x=alt.X("median_output_tokens_per_second", title="Median Output Tok/s (Log Scale)", scale=alt.Scale(type="log", domain=[min_range, max_range])),
            # Set the y axis value and title
            y=alt.Y("intelligence_index_score:Q", title="Intelligence Index Score"),
            # Set the color value, fix the color mapping, and show all legend entries
            color=alt.Color("creator_name:N", title="Creator", legend=alt.Legend(symbolLimit=creator_count), scale=alt.Scale(domain=data["creator_name"].unique().tolist())),
            # Set a fixed size for the points
            size=alt.SizeValue(250),
            # Set the tooltip values and titles
            tooltip=[
                alt.Tooltip("name:N", title="Model"),
                alt.Tooltip("creator_name:N", title="Creator"),
                alt.Tooltip("release_date:N", title="Release Date", formatType="time"),
                alt.Tooltip("intelligence_index_score:Q", title="Intelligence Index Score"),
                alt.Tooltip("gpqa_score:Q", title="GPQA Score"),
                alt.Tooltip("hle_score:Q", title="HLE Score"),
                alt.Tooltip("lcr_score:Q", title="LCR Score"),
                alt.Tooltip("terminalbench_v4_0_score:Q", title="Terminal-Bench V4 Score"),
                alt.Tooltip("median_output_tokens_per_second:Q", title="Median Output Tok/s"),
                alt.Tooltip("median_time_to_first_token_seconds:Q", title="Median Time to First Token"),
                alt.Tooltip("median_time_to_first_answer_token:Q", title="Median Time to First Answer Token")
            ]
        )
        # Add panning and zooming to the chart
        .interactive()
    )

    # Save the intelligence vs. speed chart
    intelligence_vs_speed_chart.save(CHART_OUTPUT_DIR / "intelligence_vs_speed.html")

    return intelligence_vs_speed_chart

def intelligence_vs_cost(data):
    # Calculate the output price range for the log axis with padding
    output_min_price = data["price_1m_output_tokens"].min()
    if output_min_price - (output_min_price * .10) > 0:
        output_min_range = output_min_price - (output_min_price * .10)
    elif output_min_price - (output_min_price * .05) > 0:
        output_min_range = output_min_price - (output_min_price * .05)
    else:
        output_min_range = output_min_price
    output_max_price = data["price_1m_output_tokens"].max()
    output_max_range = output_max_price + (output_max_price * .10)

    # Calculate the input price range for the log axis with padding
    input_min_price = data["price_1m_input_tokens"].min()
    if input_min_price - (input_min_price * .10) > 0:
        input_min_range = input_min_price - (input_min_price * .10)
    elif input_min_price - (input_min_price * .05) > 0:
        input_min_range = input_min_price - (input_min_price * .05)
    else:
        input_min_range = input_min_price
    input_max_price = data["price_1m_input_tokens"].max()
    input_max_range = input_max_price + (input_max_price * .10)

    # Set the options for cost type
    cost_options = ["Input", "Output"]

    # Create the cost type selection parameter
    cost_select = alt.param(
        name="cost_pick",
        value="Output",
        bind=alt.binding_select(options=cost_options, name="Cost Type: ")
    )

    # Set creator options and get the creator count
    creator_count = len(data["creator_name"].unique().tolist())
    creator_options = ["All"] + data["creator_name"].unique().tolist()

    # Create the creator selection parameter
    creator_select = alt.param(
        name="creator_pick",
        value="All",
        bind=alt.binding_select(options=creator_options, name="Creator: ")
    )

    # Calculate the minimum and maximum intelligence index scores
    min_intelligence = data["intelligence_index_score"].min()
    max_intelligence = data["intelligence_index_score"].max()

    # Create the intelligence slider parameter
    intelligence_slider = alt.param(name="intelligence_min", value=min_intelligence, bind=alt.binding_range(min=min_intelligence, max=max_intelligence, step=1.0, name="Minimum score: "))

    # Create the intelligence vs. cost chart
    intelligence_vs_cost_chart = (
        # Set the dataset, width, height, and title for the chart
        alt.Chart(data, width=950, height=370, title=alt.Title(alt.expr(f'"Intelligence vs. " + cost_pick + " Price Per 1M Tokens"')))
        # Add the cost type selector, creator selector, and intelligence slider
        .add_params(cost_select, creator_select, intelligence_slider)
        # Filter the creator and intelligence based on user selection
        .transform_filter(
            "((creator_pick == 'All') || (datum.creator_name == creator_pick)) &&"
            "(datum.intelligence_index_score >= intelligence_min)"
        )
        # Utilize circles for the marker for a scatter chart
        .mark_circle()
        .encode(
            # Set the x axis value, title, scale, and range
            x=alt.X("price:Q", title="Price Per 1M Tokens (Log Scale)", scale=alt.Scale(type="log", domain=[alt.ExprRef(alt.expr.if_(cost_select == "Output", output_min_range, input_min_range)), alt.ExprRef(alt.expr.if_(cost_select == "Output", output_max_range, input_max_range))])),
            # Set the y axis value and title
            y=alt.Y("intelligence_index_score:Q", title="Intelligence Index Score"),
            # Set the color value, fix the color mapping, and show all legend entries
            color=alt.Color("creator_name:N", title="Creator", legend=alt.Legend(symbolLimit=creator_count), scale=alt.Scale(domain=data["creator_name"].unique().tolist())),
            # Set a fixed size for the points
            size=alt.SizeValue(250),
            # Set the tooltip values and titles
            tooltip=[
                alt.Tooltip("name:N", title="Model"),
                alt.Tooltip("creator_name:N", title="Creator"),
                alt.Tooltip("release_date:N", title="Release Date", formatType="time"),
                alt.Tooltip("intelligence_index_score:Q", title="Intelligence Index Score"),
                alt.Tooltip("gpqa_score:Q", title="GPQA Score"),
                alt.Tooltip("hle_score:Q", title="HLE Score"),
                alt.Tooltip("lcr_score:Q", title="LCR Score"),
                alt.Tooltip("terminalbench_v4_0_score:Q", title="Terminal-Bench V4 Score"),
                alt.Tooltip("price_1m_input_tokens:Q", title="Input Price Per 1M Tokens"),
                alt.Tooltip("price_1m_output_tokens:Q", title="Output Price Per 1M Tokens")
            ]
        )
        # Create column for cost metric based on the user selection
        .transform_calculate(
            price="cost_pick == 'Output' ? datum.price_1m_output_tokens : datum.price_1m_input_tokens"
        )
        # Add panning and zooming to the chart
        .interactive()
    )

    # Save the intelligence vs. cost chart
    intelligence_vs_cost_chart.save(CHART_OUTPUT_DIR / "intelligence_vs_cost.html")

    return intelligence_vs_cost_chart

def model_rankings(data):
    # Set the options for comparison
    compare_options = ["Intelligence Index Score", "Input Price Per 1M Tokens", "Output Price Per 1M Tokens", "Median Output Tokens Per Second"]

    # Create the comparison metric selection parameter
    compare_select = alt.param(
        name="compare_pick",
        value="Intelligence Index Score",
        bind=alt.binding_select(options=compare_options, name="Comparison Metric: ")
    )

    # Set creator options and get the creator count
    creator_count = len(data["creator_name"].unique().tolist())
    creator_options = ["All"] + data["creator_name"].unique().tolist()

    # Create the creator selection parameter
    creator_select = alt.param(
        name="creator_pick",
        value="All",
        bind=alt.binding_select(options=creator_options, name="Creator: ")
    )

    # Create the model rankings chart
    model_rankings_chart = (
        # Set the dataset, width, height, and title for the chart
        alt.Chart(data, width=950, height=370, title=alt.Title(alt.expr(f'"Top models by " + compare_pick')))
        # Add the comparison metric selector and the creator selector
        .add_params(compare_select, creator_select)
        # Filter the creator based on user selection
        .transform_filter(
            "((creator_pick == 'All') || (datum.creator_name == creator_pick))"
        )
        # Utilize bars for the marker for a bar chart
        .mark_bar()
        .encode(
            # Set the x axis value, title, and sort it
            x=alt.X("name:N", title="Model", sort=alt.SortField('sort_data', order='descending'), axis=alt.Axis(labelLimit=0, labelAngle=-60)),
            # Set the y axis value and title
            y=alt.Y("compare_data:Q", title="Value"),
            # Set the color value, fix the color mapping, and show all legend entries
            color=alt.Color("creator_name:N", title="Creator", legend=alt.Legend(symbolLimit=creator_count), scale=alt.Scale(domain=data["creator_name"].unique().tolist())),
            # Set a fixed size for the bars

            # Set the tooltip values and titles
            tooltip=[
                alt.Tooltip("name:N", title="Model"),
                alt.Tooltip("creator_name:N", title="Creator"),
                alt.Tooltip("release_date:N", title="Release Date", formatType="time"),
                alt.Tooltip("intelligence_index_score:Q", title="Intelligence Index Score"),
                alt.Tooltip("gpqa_score:Q", title="GPQA Score"),
                alt.Tooltip("hle_score:Q", title="HLE Score"),
                alt.Tooltip("lcr_score:Q", title="LCR Score"),
                alt.Tooltip("terminalbench_v4_0_score:Q", title="Terminal-Bench V4 Score"),
                alt.Tooltip("price_1m_input_tokens:Q", title="Input Price Per 1M Tokens"),
                alt.Tooltip("price_1m_output_tokens:Q", title="Output Price Per 1M Tokens"),
                alt.Tooltip("median_output_tokens_per_second:Q", title="Median Output Tok/s"),
                alt.Tooltip("median_time_to_first_token_seconds:Q", title="Median Time to First Token"),
                alt.Tooltip("median_time_to_first_answer_token:Q", title="Median Time to First Answer Token")
            ]
        )
        # Add panning and zooming to the chart
        .interactive()
        # Create column for comparison metric based on the user selection as well as a column to sort intelligence or speed in descending order and input or output price in ascending order
        .transform_calculate(
            compare_data="compare_pick == 'Intelligence Index Score' ? datum.intelligence_index_score : compare_pick == 'Input Price Per 1M Tokens' ? datum.price_1m_input_tokens : compare_pick == 'Output Price Per 1M Tokens' ? datum.price_1m_output_tokens : datum.median_output_tokens_per_second",
            sort_data="compare_pick == 'Intelligence Index Score' ? datum.intelligence_index_score : compare_pick == 'Input Price Per 1M Tokens' ? -datum.price_1m_input_tokens : compare_pick == 'Output Price Per 1M Tokens' ? -datum.price_1m_output_tokens : datum.median_output_tokens_per_second"
        )
        # Assign ranks for the values in the newly created column for the comparison data and sort the data
        .transform_window(
            rank='rank(compare_data)', sort=[alt.SortField('sort_data', order='descending')]
        )
        # Filter the data to the model configurations with rank 1-10
        .transform_filter(
            (alt.datum.rank <= 10)
        )
    )

    # Save the model rankings chart
    model_rankings_chart.save(CHART_OUTPUT_DIR / "model_rankings.html")

    return model_rankings_chart

def create_visualizations(data):
    CHART_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Create the intelligence vs. speed chart
    intelligence_vs_speed_chart = intelligence_vs_speed(data)

    # Create the intelligence vs. cost chart
    intelligence_vs_cost_chart = intelligence_vs_cost(data)

    # Create the model rankings chart
    model_rankings_chart = model_rankings(data)

    return intelligence_vs_speed_chart, intelligence_vs_cost_chart, model_rankings_chart
