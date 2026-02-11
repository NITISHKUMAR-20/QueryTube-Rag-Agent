import streamlit as st
from src.ingest import extract_video_id, get_transcript_chunks
from src.vector_store import create_vector_db
from src.rag import get_rag_chain

st.set_page_config(page_title="YOUTUBE-AGENT", layout="wide")

st.title(" ⚡RAG-AGENT: Chat with YouTube ")

# Sidebar for Video Input
with st.sidebar:
    video_url = st.text_input("YouTube Video URL")
    if st.button("Process Video"):
        if video_url:
            with st.spinner("Downloading transcript & Embedding..."):
                vid_id = extract_video_id(video_url)
                chunks = get_transcript_chunks(vid_id)
                
                if chunks:
                    vector_store = create_vector_db(chunks)
                    st.session_state.vector_store = vector_store
                    st.session_state.chain = get_rag_chain(vector_store)
                    st.success("Video Processed! Ask away.")
                else:
                    st.error("Could not retrieve transcript.")

# Main Chat Interface
if "chain" in st.session_state:
    user_query = st.chat_input("Ask something about the video...")
    
    if user_query:
        # User Message
        with st.chat_message("user"):
            st.write(user_query)
        
        # AI Response
        with st.chat_message("assistant"):
            try:
                response = st.session_state.chain.invoke({"query": user_query})
                st.write(response["result"])

                # Show Sources
                with st.expander("View Source Timestamps"):
                    for doc in response["source_documents"]:
                        source_link = doc.metadata.get("source", "#")
                        st.markdown(f"- [Jump to segment]({source_link})")
                        st.caption(doc.page_content[:150] + "...")
            except Exception as e:
                # Detect Groq decommission error and give actionable guidance
                err_text = str(e)
                if "decommissioned" in err_text or "model" in err_text:
                    st.error(
                        "Model error: the Groq model configured has been decommissioned. "
                        "Set the environment variable GROQ_MODEL to a currently supported model (see https://console.groq.com/docs/deprecations)."
                    )
                else:
                    st.error(f"Error generating response: {err_text}")