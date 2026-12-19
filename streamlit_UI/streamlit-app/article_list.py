import streamlit as st
from data import load, role_path_key


def render_role_page(title: str, role: str) -> None:
    st.title(title)
    path_label = st.sidebar.radio("Mapping method", ["Manual", "LLM"])
    path_key = role_path_key(path_label)

    articles = load([role], path_key=path_key)
    st.subheader(f"Articles mapped via **{path_label}** method")

    if not articles:
        st.info(f"No article mapped")
        return

    st.write(f"{len(articles)} articles mapped")
    for a in articles:
        st.subheader(a.get("title"))
        st.caption(f"{a.get('source')} {a.get('pub_date')}")
        if a.get("link"):
            st.markdown(f"Open article: {a['link']}")

        cols = st.columns(2)
        with cols[0]:
            st.write("**Manual mapping:** " + (", ".join(a.get("roles_manual") or []) or "none"))
        with cols[1]:
            st.write("**LLM mapping:** " + (", ".join(a.get("roles_llm") or []) or "none"))

        content = a.get("content") or {}
        content_criteria = []
        for key, value in content.items():
            if value:
                content_criteria.append(key)
                
        if content_criteria:
            st.write("**Content criteria:** " + ", ".join(content_criteria))

        if a.get("role_scores"):
            with st.expander("Job role scores"):
                st.json(a["role_scores"])
        with st.expander("Article quality criteria score"):
            st.json(a.get("scores", {}))
        with st.expander("Article content criteria score"):
            st.json(content)
        st.divider()
