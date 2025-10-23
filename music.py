import streamlit as st

st.set_page_config(page_title='Taylor Swift ', page_icon='🎵')

images = [
    {
        'url': 'https://p3fx.kgimg.com/stdmusic/240/20210824/20210824083057186786.jpg',
        'parm': '🎵'
    }
]

audio_file = 'D:/streamlit_env/Taylor+Swift+-+Style.mp3'

if 'ind' not in st.session_state:
    st.session_state['ind'] = 0

st.image(images[st.session_state['ind']]['url'], caption=images[st.session_state['ind']]['parm'])


st.audio(audio_file, format='audio/mp3')
