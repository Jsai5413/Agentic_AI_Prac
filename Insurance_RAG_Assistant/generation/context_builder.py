
def build_context(retrieved_chunks):

    context_parts = []
    sources = {}

    for chunk in retrieved_chunks:

        metadata = chunk["metadata"]

        document_name = metadata.get(
            "document_name", "Unknown document"
        )

        page_number = metadata.get(
            "page_number", "Unknown page"
        )

        # One source label for each unique document + page.
        source_key = (document_name, page_number)

        existing_source = next(
            (
                source_id
                for source_id, source in sources.items()
                if (
                    source["document_name"],
                    source["page_number"]
                ) == source_key
            ),
            None
        )

        if existing_source is None:

            source_id = f"S{len(sources) + 1}"

            sources[source_id] = {
                "document_name": document_name,
                "page_number": page_number
            }

        else:
            source_id = existing_source

        context_parts.append(
            f"""
SOURCE [{source_id}]
Document: {document_name}
Page: {page_number}
Policy content:
{chunk["text"]}
"""
        )

    context = "\n\n".join(context_parts)

    return context, sources
