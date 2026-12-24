from slack_sdk import WebClient, models
from slack_sdk.models import views, blocks
from slack_sdk.models.blocks import RichTextElementParts

projects: list[blocks.CardBlock] = [
    blocks.CardBlock(
        hero_image=blocks.ImageElement(image_url="https://windsor.surf/Windsor.preview.png", alt_text="A large image showing a white square sitting below a mysterious outlined orb."),
        icon=blocks.ImageElement(image_url="https://windsor.surf/Windsor.icon.png", alt_text="The Windsor icon."),
        title="Windsor",
        subtitle="Windsor is free and available online! Play today!",
        body="Windsor is a game made by skavvy as a submission for Terra YSWS. Ever since skavvy dropped out of Terra, it has kept evolving as a Demo, and maybe even a full version!",
        actions=[blocks.LinkButtonElement(text="Play Windsor.",url="https://windsor.surf/")]
    )
]

def sleeping() -> views.View:
    view = views.View("home")
    
    view.blocks.append(
        blocks.MarkdownBlock(
            text=":zzz: im sleeping, go look at the carousel or something..."
        )
    )
    
    view.blocks.append(
        blocks.CarouselBlock(elements=projects)
    )
    
    return view

def awake() -> views.View:
    view = views.View("home")
    
    view.blocks.append(
        blocks.RichTextBlock(
            elements=[
                blocks.RichTextSectionElement(
                    elements=[
                        RichTextElementParts.Text(text="haii! im skavvy's little helper! im friends with cris' luna, too :3\nyou should check out some of skavvy's projects! she makes cool stuff like this.")
                    ]
                )
            ]
        )
    )
    
    view.blocks.append(
        blocks.CarouselBlock(elements=projects)
    )
    
    return view