#!/usr/bin/env python3
"""
Streamlit Web App for Perfume Ad AI Agent
Mobile-friendly interface for generating and posting perfume ads
"""

import streamlit as st
import os
from pathlib import Path
from src.config import config
from src.ad_generator import AdGenerator
from src.instagram_poster import InstagramPoster

# Page configuration
st.set_page_config(
    page_title="Perfume Ad AI Agent",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for mobile-friendly design
st.markdown("""
    <style>
    .main {
        padding: 1rem;
    }
    .stButton>button {
        width: 100%;
        margin-top: 0.5rem;
    }
    div[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlockWrapper"] {
        gap: 1rem;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 0.25rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    .error-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 0.25rem;
        padding: 1rem;
        margin: 1rem 0;
    }
    @media (max-width: 768px) {
        .main .block-container {
            padding-top: 1rem;
            padding-bottom: 1rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("🌸 Perfume Ad AI Agent")
st.markdown("Generate beautiful AI-powered perfume advertisements and post them to Instagram")

# Sidebar - Settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    st.subheader("Brand Information")
    brand_name = st.text_input(
        "Brand Name",
        value=config.brand_name or "Your Brand",
        help="Enter your perfume brand name"
    )
    
    perfume_name = st.text_input(
        "Perfume Name",
        value=config.perfume_name or "Signature Scent",
        help="Enter the name of your perfume"
    )
    
    perfume_description = st.text_area(
        "Perfume Description",
        value=config.perfume_description or "A luxurious fragrance with notes of...",
        help="Describe your perfume for better AI generation",
        height=100
    )
    
    brand_style = st.text_input(
        "Brand Style",
        value=config.brand_style or "elegant, modern, luxurious",
        help="Style keywords for ad generation (comma-separated)"
    )
    
    st.divider()
    
    st.subheader("Generation Options")
    num_variations = st.slider(
        "Number of Variations",
        min_value=1,
        max_value=5,
        value=1,
        help="How many ad variations to generate"
    )
    
    st.divider()
    
    st.subheader("Posting Options")
    post_to_instagram = st.checkbox(
        "Post to Instagram",
        value=False,
        help="Uncheck to generate ads without posting (safe mode)"
    )
    
    verify_creds = st.button("🔍 Verify Credentials")
    
    if verify_creds:
        with st.spinner("Verifying Instagram credentials..."):
            try:
                poster = InstagramPoster()
                if poster.verify_credentials():
                    st.success("✅ Instagram credentials are valid!")
                else:
                    st.error("❌ Instagram credentials verification failed!")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📝 Ad Configuration")
    
    st.subheader("Custom Prompt (Optional)")
    custom_prompt = st.text_area(
        "Custom Prompt",
        placeholder="Enter a custom prompt for ad generation...",
        help="Leave empty to use the perfume description",
        height=100
    )
    
    st.divider()
    
    st.header("🎨 Preview & Generate")
    
    if st.button("🚀 Generate Ad(s)", use_container_width=True, type="primary"):
        # Update config with user inputs
        config.brand_name = brand_name
        config.perfume_name = perfume_name
        config.perfume_description = perfume_description
        config.brand_style = brand_style
        
        # Validate config
        errors = config.validate()
        if errors:
            st.markdown('<div class="error-box">❌ Configuration errors:\n<ul>' + 
                       ''.join(f'<li>{e}</li>' for e in errors) + '</ul></div>', 
                       unsafe_allow_html=True)
        else:
            # Generate ads
            results = []
            for i in range(num_variations):
                st.markdown(f"### 🎲 Variation {i + 1}/{num_variations}")
                
                with st.spinner(f"Generating variation {i + 1}..."):
                    try:
                        generator = AdGenerator()
                        image_path, caption = generator.generate_ad(
                            custom_prompt if custom_prompt else None
                        )
                        
                        result = {
                            "variation": i + 1,
                            "image_path": image_path,
                            "caption": caption
                        }
                        
                        # Display generated content
                        st.image(image_path, use_column_width=True, caption=f"{brand_name} - {perfume_name}")
                        
                        with st.expander("📝 View Caption"):
                            st.write(caption)
                        
                        # Post to Instagram if enabled
                        if post_to_instagram:
                            with st.spinner("Posting to Instagram..."):
                                try:
                                    poster = InstagramPoster()
                                    post_result = poster.post_ad(image_path, caption)
                                    result.update(post_result)
                                    
                                    if post_result.get('success'):
                                        st.markdown('<div class="success-box">✅ Successfully posted to Instagram!</div>', 
                                                   unsafe_allow_html=True)
                                        st.info(f"🆔 Post ID: {post_result.get('post_id')}")
                                    else:
                                        st.markdown('<div class="error-box">❌ Failed to post to Instagram</div>', 
                                                   unsafe_allow_html=True)
                                except Exception as e:
                                    st.error(f"❌ Error posting: {str(e)}")
                                    result['posted'] = False
                                    result['success'] = False
                        else:
                            st.info("⏭️  Skipping Instagram posting (safe mode)")
                            result['posted'] = False
                        
                        results.append(result)
                        
                    except Exception as e:
                        st.error(f"❌ Error generating variation {i + 1}: {str(e)}")
                
                st.divider()
            
            # Summary
            st.header("📊 Summary")
            st.success(f"✨ Generated {len(results)} ad(s) successfully!")
            
            for result in results:
                with st.expander(f"Variation {result['variation']} Details"):
                    st.write(f"📁 Image Path: {result['image_path']}")
                    st.write(f"✅ Posted: {'Yes' if result.get('posted') else 'No'}")
                    if result.get('post_id'):
                        st.write(f"🆔 Post ID: {result.get('post_id')}")

with col2:
    st.header("ℹ️ Information")
    
    st.info("""
    **How to Use:**
    
    1. Configure brand settings in the sidebar
    2. Choose generation options
    3. Optionally enter a custom prompt
    4. Click "Generate Ad(s)" to create your ad
    5. Enable "Post to Instagram" to auto-post (requires valid credentials)
    """)
    
    st.warning("""
    **Safe Mode:**
    
    Leave "Post to Instagram" unchecked to generate ads without posting.
    Review the generated content before posting!
    """)
    
    st.subheader("💡 Tips")
    st.markdown("""
    - Use descriptive brand styles for better results
    - Generate multiple variations to choose the best
    - Always verify credentials before enabling auto-post
    - Monitor your API usage to stay within limits
    """)
    
    st.subheader("🔗 Resources")
    st.markdown("""
    - [Instagram API Docs](https://developers.facebook.com/docs/instagram-api)
    - [OpenAI API Docs](https://platform.openai.com/docs)
    - [Streamlit Docs](https://docs.streamlit.io)
    """)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <small>Perfume Ad AI Agent • Built with Streamlit</small>
</div>
""", unsafe_allow_html=True)
