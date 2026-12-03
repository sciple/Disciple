# -*- coding: UTF-8 -*-

import os
import glob
import re
import shutil
from jinja2 import Template, Environment, FileSystemLoader
# import time
# import datetime
# from datetime import timedelta

ENV = Environment(loader=FileSystemLoader('../templates'))

def cleanup_directory(directory, extension):
    """
    Remove all files with `extension` from the `directory`
    """
    for root, dirs, files in os.walk(directory):
        for current_file in files:
            if "JOA" not in current_file:
                for ext in extension:
                    if "." + ext in current_file:
                        os.remove(os.path.join(root, current_file))

#----------------------------------------------------
# functions to build pages in the 'docs' folder
#----------------------------------------------------
def build_home(template_to_load,file_name,page_title,description,social_media_title,social_media_img,keywords=None,latest_articles=[]):
    html = ENV.get_template(template_to_load)
    formatted_html = html.render(page_title=page_title,description=description,social_media_title=social_media_title,social_media_img=social_media_img,keywords=keywords,latest_articles=latest_articles)
    html_out = open("../docs/" + file_name + ".html","w",encoding="utf-8")
    html_out.write(formatted_html)
    html_out.close()

def build_about(template_to_load,file_name,page_title,description,social_media_title,social_media_img,keywords=None):
    html = ENV.get_template(template_to_load)
    formatted_html = html.render(page_title=page_title,description=description,social_media_title=social_media_title,social_media_img=social_media_img,keywords=keywords)
    html_out = open("../docs/" + file_name + ".html","w",encoding="utf-8")
    html_out.write(formatted_html)
    html_out.close()

def build_CV(template_to_load,file_name,page_title,description,social_media_title,social_media_img,keywords=None):
    html = ENV.get_template(template_to_load)
    formatted_html = html.render(page_title=page_title,description=description,social_media_title=social_media_title,social_media_img=social_media_img,keywords=keywords)
    html_out = open("../docs/" + file_name + ".html","w",encoding="utf-8")
    html_out.write(formatted_html)
    html_out.close()

def build_articles(template_to_load, file_name, page_title, description, social_media_title, social_media_img, keywords=None, articles_list=[]):
    html = ENV.get_template(template_to_load)
    formatted_html = html.render(page_title=page_title,description=description, social_media_title=social_media_title, social_media_img=social_media_img, keywords=keywords, articles_list=articles_list)
    html_out = open("../docs/" + file_name + ".html","w",encoding="utf-8")
    html_out.write(formatted_html)
    html_out.close()

def build_article_page(template_to_load, file_name, page_title, description, social_media_title, social_media_img, text, front_image, caption, date, tags=None, relative_path="../"):
    html = ENV.get_template(template_to_load)
    formatted_html = html.render(page_title=page_title, description=description, social_media_title=social_media_title, social_media_img=social_media_img, tags=tags, date=date, text=text, relative_path=relative_path, front_image=front_image, caption=caption)
    html_out = open("../docs/articles/" + file_name + ".html","w",encoding="utf-8")
    html_out.write(formatted_html)
    html_out.close()



def four_o_four_page(template_to_load, page_title):
    html = ENV.get_template(template_to_load)
    formatted_html = html.render(page_title=page_title)
    html_out = open("../docs/404.html", "w", encoding="utf-8")
    html_out.write(formatted_html)
    html_out.close()


def clean_string(string_in):
    '''
    remove punctuation from a string
    '''
    punc = '''!()-[]{};:'"\,<>./?@#$%^&*~'''
    for ele in string_in:
        if ele in punc:
            string_in = string_in.replace(ele, "")
    return string_in


def escape_math(tex):
    """
    Make TeX safe inside HTML: escape < and >, and & unless it already
    starts an HTML entity (articles use entities such as &and; or &#8899;).
    """
    tex = re.sub(r"&(?!#?\w+;)", "&amp;", tex)
    return tex.replace("<", "&lt;").replace(">", "&gt;")


def parse_text_to_mathjax(line_in):
    """
    Works on lines of text
    to replace the single dollar sign with "\(" and "\)
    so to have inline math according to mathjax syntax
    """

    if "$$" not in line_in:
        print()
        print("Single dollar sign detected  |  ", line_in)

        tmp = line_in.split('$')
        line_out = ''
        for i,s in enumerate(tmp):
            if i % 2 != 0:
                # line += '<code>' + s + '</code>'
                line_out += '\\(' + escape_math(s) + '\\)'
            else:
                line_out += s

        # print(line_out)
        return(line_out)



os.path.join("..","docs")

cleanup_directory('../docs/', ['html'])
cleanup_directory('../docs/media/', ['png', 'jpg', 'gif'])

# copy the media folder to the docs folder
shutil.copytree('../content/media', '../docs/media',dirs_exist_ok=True)

four_o_four_page(template_to_load="404.html", page_title="404")

#--------------------------------------------------------------------------
# Parse articles

articles = []

for file_path in glob.glob(os.path.join("..","content","articles","*.md")):
    post = {}
    post['type'] = "publish"
    post['text'] = ""
    post["image"] = ""
    post["frontpage"] = ""
    post["caption"] = ""
    post["tags"] = ""
    with open(file_path, 'r') as f:
        dump = [i.strip() for i in f.readlines() if i.strip() != '']
    
    # Detect draft posts
    for line in dump:
        if '+draft' in line:
            post['type'] = 'draft'

    # Only build to production post types that are not DRAFTS
    if post['type'] != 'draft':

        math_block = None  # lines of an open multi-line $$ ... $$ block
        for line in dump:
            # Multi-line display math: collect everything between an opening
            # and a closing $$ into one element, so MathJax sees it whole.
            if math_block is not None:
                math_block.append(line)
                if line.endswith("$$"):
                    post["text"] += '<div class="math">' + escape_math("\n".join(math_block)) + "</div>"
                    math_block = None
                continue
            if line.startswith("$$") and (line == "$$" or not line.endswith("$$")):
                math_block = [line]
                continue

            if "# " in line:
                post['title'] = line.strip('#').title()
            elif '+date' in line:
                tmp = line.split('+date')[1].strip('_').strip()
                post["date"] = tmp
            elif '+tags' in line:
                tmp = line.split('+tags')[1].strip()
                post["tags"] = tmp
            elif '+caption' in line:
                tmp = line.split('+caption')[1].strip()
                post["caption"] = tmp
            elif '+frontpage' in line:
                tmp = line.split('![](../media/')[1].strip(')')
                post["frontpage"] = tmp
            elif "$$" in line:
                post["text"] += "<p>" + escape_math(line) + "</p>"
            elif "$" in line:
                line = parse_text_to_mathjax(line)
                print(line)
                if line != None:
                    post["text"] += "<p>" + line + "</p>"
            else:

                # line = tmp
                # if '$' in line:
                    # print()
                    # if "$$" in line:
                        # print() 
                    #     tmp = line.split('$$')
                    #     line = '<pre>' + line.lstrip('$$').rstrip('$$') + '</pre>'
                    # else:
                        # print()
                    
                        # tmp = line.split('$')
                        # line = ''
                        # for i,s in enumerate(tmp):
                            # if i % 2 != 0:
                            #     print()

                            #     line += '<code>'+s+'</code>'
                            # else:
                            #     print()

                        # line += s

                post["text"] += "<p>" + line + "</p>"

            post["link"] = clean_string("_".join(post['title'].lower().split()))
        
        # Build excerpt
        if len(post["text"]) > 200:
            tmp = post["text"].split("</p>")[:2]
            SHORT = "</p>".join(i for i in tmp)
            post["short_text"] = SHORT + ' <a href="articles/' + post["link"] + '.html">Read more ...</a></p>'
        else:
            post["short_text"] = post["text"]
        
        print("- ", post["title"])

        articles.append(post)
        articles.sort(key=lambda x:x['date'], reverse=True) # sort articles by date of creation



# Latest articles to show on the front page (n=5)
LATEST_ARTICLES = articles[:5]

# HOME PAGE
build_home(template_to_load='home.html',
                file_name="index",
                page_title="Leonardo Restivo | Ramblings",
                description="Ramblings about the fabric of the universe",
                social_media_title="Leonardo Restivo | Ramblings",
                social_media_img="xxx",
                keywords="ideas,brainstorming,journal,diary,blog",
                latest_articles=LATEST_ARTICLES)

build_about(template_to_load='about.html',
                file_name="about",
                page_title="Leonardo Restivo | Ramblings",
                description="something something",
                social_media_title="xxx",
                social_media_img="xxx",
                keywords="ideas,life,fabric of the universe")

build_CV(template_to_load='leonardo_restivo_cv.html',
                file_name="leonardo_restivo_cv",
                page_title="Leonardo Restivo | CV",
                description="Cognitive scientist and mouse behavioral neuroscientist. Explore my professional CV and research experience.",
                social_media_title="xxx",
                social_media_img="xxx",
                keywords="leonardo restivo,curriculum vitae,cv,professional experience,education")

build_articles(template_to_load='articles.html',
                file_name="articles",
                page_title="Leonardo Restivo | Ramblings",
                description="list of articles on this site",
                social_media_title="xxx",
                social_media_img="xxx",
                keywords="xxx",
                articles_list=articles)


for post in articles:
    build_article_page(template_to_load='article_page.html',
                    file_name=post["link"],
                    page_title=post["title"],
                    description=post["title"],
                    social_media_title=post["title"],
                    social_media_img=post["image"],
                    tags=post["tags"],
                    date=post["date"],
                    text=post["text"],
                    front_image=post["frontpage"],
                    caption=post["caption"])
print('\n\n')
print('>>> All articles successfully updated! <<<')
print('\n\n')
