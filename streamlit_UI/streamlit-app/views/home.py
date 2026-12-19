import streamlit as st
from data import load

st.title("CTI Feed")

articles = load()
if not articles:
    st.info("No articles, try again by reloading the page")
else:
    st.write(f"{len(articles)} articles")
    for a in articles:
        st.subheader(a.get("title", "Untitled"))
        st.caption(f"{a.get('source')}  {a.get('pub_date')}")
        if a.get("link"):
            st.markdown(f"Open article: {a['link']}")

        st.write("**Manual mapping:** " + (", ".join(a.get("roles_manual") or []) or "none"))
        st.write("**LLM mapping:** " + (", ".join(a.get("roles_llm") or []) or "none"))

        content = a.get("content") or {}
        content_criteria = []
        for key, value in content.items():
            if value:
                content_criteria.append(key)

        if content_criteria:
            st.write("**Content criteria:** " + ", ".join(content_criteria))

        with st.expander("Job role scores"):
            st.json(a.get("role_scores", {}))
        with st.expander("Article quality criteria score"):
            st.json(a.get("scores", {}))
        with st.expander("Article content criteria score"):
            st.json(content)
        st.divider()
