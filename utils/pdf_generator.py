from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.styles import getSampleStyleSheet



def create_pdf(text,path):


    doc=SimpleDocTemplate(path)


    styles=getSampleStyleSheet()

    story=[]


    for line in text.split("\n"):

        story.append(
            Paragraph(
                line,
                styles["BodyText"]
            )
        )

        story.append(
            Spacer(1,12)
        )


    doc.build(story)


    return path