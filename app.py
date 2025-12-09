"""Conversor de unidades de almacenamiento digital."""

import json

import streamlit as st


state = st.session_state

if 'unit_conversions' not in state:
    with open('unit_conversions.json', 'r') as file:
        state['unit_conversions'] = json.load(file)

if 'output_quantity' not in st.session_state:
    st.session_state['output_quantity'] = 0

for key in ['selected_magnitude', 'input_string', 'output_string']:
    if key not in state:
        state[key] = ''

magnitudes = sorted(state.unit_conversions.keys())


def reset_output_metric():
    """Reset conversion strings and calculated result."""
    state['input_string'] = ''
    state['output_string'] = ''
    state['output_quantity'] = 0


def convert(qty: float, magnitude: str, input_unit: str,
            output_unit: str, precision: int = 2) -> float:
    """
    Perform the calculation based on input parameters.

    Args:
        qty: Input quantity to convert
        magnitude: Type of magnitude (e.g., 'storage')
        input_unit: Unit of origin
        output_unit: Unit of destination
        precision: Decimal places for the result

    Returns:
        Converted quantity as float or int (if precision is 0)
    """
    input_conversion_factor = state.unit_conversions[magnitude][input_unit]
    output_conversion_factor = state.unit_conversions[magnitude][output_unit]
    result = round(
        qty * input_conversion_factor / output_conversion_factor,
        precision
    )

    # Return integer if precision is zero
    if precision == 0:
        return int(result)
    else:
        return result


# UI: Main title
st.title('Units Conversor')

# Select a magnitude
state['selected_magnitude'] = st.selectbox(
    'Select a magnitude to convert',
    options=magnitudes,
    on_change=reset_output_metric
)

# Get available units for the selected magnitude
available_units = state.unit_conversions[
    state['selected_magnitude']
].keys()

# First row: input and output units
col1, col2 = st.columns([1, 1])

# Column 1: input unit and quantity
with col1:
    from_unit = st.selectbox(
        'From unit:',
        options=available_units,
        on_change=reset_output_metric
    )

    input_quantity = st.number_input('Enter quantity')

# Column 2: output unit and precision
with col2:
    if from_unit:
        available_units_to = [
            i for i in available_units if i != from_unit
        ]
        to_unit = st.selectbox(
            'To unit:',
            options=available_units_to,
            on_change=reset_output_metric
        )

    precision = st.select_slider(
        'Result precision',
        options=range(6)
    )

# Conversion button and logic
if from_unit and to_unit and input_quantity:
    if st.button('Convert', width='stretch'):
        state['output_quantity'] = convert(
            input_quantity,
            state['selected_magnitude'],
            from_unit,
            to_unit,
            precision
        )

        # Format input string (integer if applicable)
        if input_quantity == int(input_quantity):
            state['input_string'] = f'{int(input_quantity)} {from_unit}'
        else:
            state['input_string'] = f'{input_quantity:.2f} {from_unit}'

        state['output_string'] = f'{state["output_quantity"]} {to_unit}'

# Display results
col1, col2 = st.columns([1, 1])

if state['output_string']:
    with col1:
        st.metric(label='', value=state['input_string'])

    with col2:
        st.metric(label='', value=state['output_string'])