import streamlit as st
import pandas as pd
from io import BytesIO
import math

# Page configuration
st.set_page_config(
    page_title="Call Processor",
    page_icon="📞",
    layout="centered"
)

# Custom CSS for clean UI
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 0.75rem;
        border-radius: 8px;
        border: none;
        font-weight: 600;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    .upload-box {
        border: 2px dashed #ccc;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        margin: 1rem 0;
    }
    h1 {
        color: #2c3e50;
        text-align: center;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Area code to state mapping
area_code_to_state = {
    '205': 'Alabama', '251': 'Alabama', '256': 'Alabama', '334': 'Alabama', '938': 'Alabama',
    '907': 'Alaska',
    '480': 'Arizona', '520': 'Arizona', '602': 'Arizona', '623': 'Arizona', '928': 'Arizona',
    '479': 'Arkansas', '501': 'Arkansas', '870': 'Arkansas',
    '209': 'California', '213': 'California', '279': 'California', '310': 'California',
    '323': 'California', '408': 'California', '415': 'California', '424': 'California',
    '442': 'California', '510': 'California', '530': 'California', '559': 'California',
    '562': 'California', '619': 'California', '626': 'California', '628': 'California',
    '650': 'California', '657': 'California', '661': 'California', '669': 'California',
    '707': 'California', '714': 'California', '747': 'California', '760': 'California',
    '805': 'California', '818': 'California', '831': 'California', '858': 'California',
    '909': 'California', '916': 'California', '925': 'California', '949': 'California',
    '951': 'California',
    '303': 'Colorado', '719': 'Colorado', '720': 'Colorado', '970': 'Colorado',
    '203': 'Connecticut', '475': 'Connecticut', '860': 'Connecticut', '959': 'Connecticut',
    '302': 'Delaware',
    '239': 'Florida', '305': 'Florida', '321': 'Florida', '352': 'Florida', '386': 'Florida',
    '407': 'Florida', '561': 'Florida', '727': 'Florida', '754': 'Florida', '772': 'Florida',
    '786': 'Florida', '813': 'Florida', '850': 'Florida', '863': 'Florida', '904': 'Florida',
    '941': 'Florida', '954': 'Florida',
    '229': 'Georgia', '404': 'Georgia', '470': 'Georgia', '478': 'Georgia', '678': 'Georgia',
    '706': 'Georgia', '762': 'Georgia', '770': 'Georgia', '912': 'Georgia',
    '808': 'Hawaii',
    '208': 'Idaho', '986': 'Idaho',
    '217': 'Illinois', '224': 'Illinois', '309': 'Illinois', '312': 'Illinois', '331': 'Illinois',
    '618': 'Illinois', '630': 'Illinois', '708': 'Illinois', '773': 'Illinois', '779': 'Illinois',
    '815': 'Illinois', '847': 'Illinois', '872': 'Illinois',
    '219': 'Indiana', '260': 'Indiana', '317': 'Indiana', '463': 'Indiana', '574': 'Indiana',
    '765': 'Indiana', '812': 'Indiana', '930': 'Indiana',
    '319': 'Iowa', '515': 'Iowa', '563': 'Iowa', '641': 'Iowa', '712': 'Iowa',
    '316': 'Kansas', '620': 'Kansas', '785': 'Kansas', '913': 'Kansas',
    '270': 'Kentucky', '364': 'Kentucky', '502': 'Kentucky', '606': 'Kentucky', '859': 'Kentucky',
    '225': 'Louisiana', '318': 'Louisiana', '337': 'Louisiana', '504': 'Louisiana', '985': 'Louisiana',
    '207': 'Maine',
    '240': 'Maryland', '301': 'Maryland', '410': 'Maryland', '443': 'Maryland', '667': 'Maryland',
    '339': 'Massachusetts', '351': 'Massachusetts', '413': 'Massachusetts', '508': 'Massachusetts',
    '617': 'Massachusetts', '774': 'Massachusetts', '781': 'Massachusetts', '857': 'Massachusetts',
    '978': 'Massachusetts',
    '231': 'Michigan', '248': 'Michigan', '269': 'Michigan', '313': 'Michigan', '517': 'Michigan',
    '586': 'Michigan', '616': 'Michigan', '734': 'Michigan', '810': 'Michigan', '906': 'Michigan',
    '947': 'Michigan', '989': 'Michigan',
    '218': 'Minnesota', '320': 'Minnesota', '507': 'Minnesota', '612': 'Minnesota', '651': 'Minnesota',
    '763': 'Minnesota', '952': 'Minnesota',
    '228': 'Mississippi', '601': 'Mississippi', '662': 'Mississippi', '769': 'Mississippi',
    '314': 'Missouri', '417': 'Missouri', '573': 'Missouri', '636': 'Missouri', '660': 'Missouri',
    '816': 'Missouri',
    '406': 'Montana',
    '308': 'Nebraska', '402': 'Nebraska', '531': 'Nebraska',
    '702': 'Nevada', '725': 'Nevada', '775': 'Nevada',
    '603': 'New Hampshire',
    '201': 'New Jersey', '551': 'New Jersey', '609': 'New Jersey', '640': 'New Jersey',
    '732': 'New Jersey', '848': 'New Jersey', '856': 'New Jersey', '862': 'New Jersey',
    '908': 'New Jersey', '973': 'New Jersey',
    '505': 'New Mexico', '575': 'New Mexico',
    '212': 'New York', '315': 'New York', '332': 'New York', '347': 'New York', '516': 'New York',
    '518': 'New York', '585': 'New York', '607': 'New York', '631': 'New York', '646': 'New York',
    '680': 'New York', '716': 'New York', '718': 'New York', '838': 'New York', '845': 'New York',
    '914': 'New York', '917': 'New York', '929': 'New York', '934': 'New York',
    '252': 'North Carolina', '336': 'North Carolina', '704': 'North Carolina', '743': 'North Carolina',
    '828': 'North Carolina', '910': 'North Carolina', '919': 'North Carolina', '980': 'North Carolina',
    '984': 'North Carolina',
    '701': 'North Dakota',
    '216': 'Ohio', '220': 'Ohio', '234': 'Ohio', '330': 'Ohio', '380': 'Ohio', '419': 'Ohio',
    '440': 'Ohio', '513': 'Ohio', '567': 'Ohio', '614': 'Ohio', '740': 'Ohio', '937': 'Ohio',
    '405': 'Oklahoma', '539': 'Oklahoma', '580': 'Oklahoma', '918': 'Oklahoma',
    '458': 'Oregon', '503': 'Oregon', '541': 'Oregon', '971': 'Oregon',
    '215': 'Pennsylvania', '223': 'Pennsylvania', '267': 'Pennsylvania', '272': 'Pennsylvania',
    '412': 'Pennsylvania', '445': 'Pennsylvania', '484': 'Pennsylvania', '570': 'Pennsylvania',
    '610': 'Pennsylvania', '717': 'Pennsylvania', '724': 'Pennsylvania', '814': 'Pennsylvania',
    '878': 'Pennsylvania',
    '401': 'Rhode Island',
    '803': 'South Carolina', '843': 'South Carolina', '854': 'South Carolina', '864': 'South Carolina',
    '605': 'South Dakota',
    '423': 'Tennessee', '615': 'Tennessee', '629': 'Tennessee', '731': 'Tennessee',
    '865': 'Tennessee', '901': 'Tennessee', '931': 'Tennessee',
    '210': 'Texas', '214': 'Texas', '254': 'Texas', '281': 'Texas', '325': 'Texas', '346': 'Texas',
    '361': 'Texas', '409': 'Texas', '430': 'Texas', '432': 'Texas', '469': 'Texas', '512': 'Texas',
    '682': 'Texas', '713': 'Texas', '726': 'Texas', '737': 'Texas', '806': 'Texas', '817': 'Texas',
    '830': 'Texas', '832': 'Texas', '903': 'Texas', '915': 'Texas', '936': 'Texas', '940': 'Texas',
    '956': 'Texas', '972': 'Texas', '979': 'Texas',
    '385': 'Utah', '435': 'Utah', '801': 'Utah',
    '802': 'Vermont',
    '276': 'Virginia', '434': 'Virginia', '540': 'Virginia', '571': 'Virginia', '703': 'Virginia',
    '757': 'Virginia', '804': 'Virginia',
    '206': 'Washington', '253': 'Washington', '360': 'Washington', '425': 'Washington',
    '509': 'Washington', '564': 'Washington',
    '304': 'West Virginia', '681': 'West Virginia',
    '262': 'Wisconsin', '414': 'Wisconsin', '534': 'Wisconsin', '608': 'Wisconsin',
    '715': 'Wisconsin', '920': 'Wisconsin',
    '307': 'Wyoming',
}


def clean_and_process_data(df):
    """Clean phone numbers and process candidate data."""
    candidate = df.copy()
    
    # Clean phone numbers - remove special characters
    candidate['Phone'] = candidate['Phone'].astype(str).str.replace(r'[-(),\s+:.]', '', regex=True)
    
    # Filter out invalid phone entries
    candidate = candidate[candidate['Phone'].notna() & 
                         (candidate['Phone'].astype(str).str.strip() != '') & 
                         (candidate['Phone'].astype(str).str.strip() != 'nan') &
                         (candidate['Phone'].astype(str).str.strip() != '#ERROR!')]
    candidate = candidate[candidate['Consultant Name'].notna() & 
                         (candidate['Consultant Name'].astype(str).str.strip() != '')]
    candidate = candidate.reset_index(drop=True)
    
    # Sort by phone
    candidate = candidate.sort_values(by='Phone').reset_index(drop=True)
    
    # Remove leading '1' from phone numbers
    candidate['Phone'] = candidate['Phone'].str.replace(r'^1', '', regex=True)
    
    # Keep only 10-digit phone numbers
    candidate = candidate[candidate['Phone'].str.len() == 10]
    candidate = candidate.reset_index(drop=True)
    
    # Remove duplicates
    candidate = candidate.drop_duplicates(subset='Phone', keep='first')
    candidate = candidate.reset_index(drop=True)
    
    # Sort by phone
    candidate = candidate.sort_values(by='Phone').reset_index(drop=True)
    
    # Add State column
    candidate['State'] = candidate['Phone'].str[:3].map(area_code_to_state)
    
    return candidate


def split_into_sheets_by_state(df):
    """Split dataframe into sheets by state name."""
    sheets = {}
    
    # Group by state and create sheets
    for state in df['State'].dropna().unique():
        state_df = df[df['State'] == state][['Consultant Name', 'Phone']].reset_index(drop=True)
        # Excel sheet names have max 31 characters
        sheet_name = state[:31]
        sheets[sheet_name] = state_df
    
    # Add unknown area codes to a separate sheet
    unknown_df = df[df['State'].isna()][['Consultant Name', 'Phone']].reset_index(drop=True)
    if len(unknown_df) > 0:
        sheets['Unknown'] = unknown_df
    
    return sheets


def create_excel_file(sheets_dict):
    """Create Excel file with multiple sheets."""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        for sheet_name, sheet_df in sheets_dict.items():
            sheet_df.to_excel(writer, sheet_name=sheet_name, index=False)
    output.seek(0)
    return output


# Main App
st.markdown("# 📞 Call Processor")
st.markdown("---")

# File Upload Section
st.markdown("### 📁 Upload Your File")
uploaded_file = st.file_uploader(
    "Choose an Excel file (.xlsx)",
    type=['xlsx', 'xls'],
    help="Upload an Excel file with 'Phone' and 'Consultant Name' columns"
)

if uploaded_file is not None:
    try:
        # Read the uploaded file
        df = pd.read_excel(uploaded_file)
        
        # Validate required columns
        required_cols = ['Phone', 'Consultant Name']
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            st.error(f"❌ Missing required columns: {', '.join(missing_cols)}")
            st.info("Your file should contain 'Phone' and 'Consultant Name' columns.")
        else:
            # Show upload success
            st.success(f"✅ File uploaded successfully! ({len(df):,} rows)")
            
            # Preview data
            with st.expander("📋 Preview Data", expanded=False):
                st.dataframe(df.head(10), use_container_width=True)
            
            st.markdown("---")
            
            # Process button
            if st.button("🚀 Process & Split by State", type="primary"):
                with st.spinner("Processing data..."):
                    # Clean and process data
                    processed_df = clean_and_process_data(df)
                    
                    if len(processed_df) == 0:
                        st.error("❌ No valid records found after processing.")
                    else:
                        # Split into 50 sheets
                        sheets = split_into_sheets_by_state(processed_df)
                        
                        # Create Excel file
                        excel_file = create_excel_file(sheets)
                        
                        # Store in session state for download
                        st.session_state['processed_file'] = excel_file
                        st.session_state['stats'] = {
                            'original': len(df),
                            'cleaned': len(processed_df),
                            'sheets': len(sheets)
                        }
            
            # Download section
            if 'processed_file' in st.session_state:
                st.markdown("---")
                st.markdown("### ✅ Processing Complete!")
                
                stats = st.session_state['stats']
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Original Rows", f"{stats['original']:,}")
                with col2:
                    st.metric("Valid Records", f"{stats['cleaned']:,}")
                with col3:
                    st.metric("States Found", stats['sheets'])
                
                st.markdown("")
                st.download_button(
                    label="📥 Download Excel File",
                    data=st.session_state['processed_file'],
                    file_name="processed_candidates.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    type="primary"
                )
                
    except Exception as e:
        st.error(f"❌ Error processing file: {str(e)}")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #888; font-size: 0.85rem;'>"
    "Upload an Excel file → Process → Download split into 50 sheets"
    "</p>",
    unsafe_allow_html=True
)
