import streamlit as st
import requests
import random
from openpyxl import load_workbook
import re
import string


workbook = load_workbook("bible_books_4.xlsx")
sheet = workbook.active

def theser(firstser,secser):
    def seaching(search_value):
        for row in sheet.iter_rows():
            for cell in row:
                if cell.value == search_value:
                    return cell.coordinate

    a=(re.findall(r'\d+',seaching(firstser))[0])
    b=(re.findall(r'[A-Za-z]+',seaching(secser))[0])
    start_col=sheet[f"{b}{a}"].value
    return start_col


def versess():
    row=random.choice(string.ascii_uppercase[:23])
    cols=str(random.randint(74,93))
    ans=sheet[f"{row}{cols}"].value
    single_verse=ans.lower()
    a=(re.findall(r'[A-Za-z]+',single_verse))
    b=(re.findall(r'\d+',single_verse))
    return a[0],b[0],b[1]

def bible_verse(book,chapter,verse):
    url=f"https://cdn.jsdelivr.net/gh/wldeh/bible-api/bibles/en-kjv/books/{book}/chapters/{chapter}/verses/{verse}.json"
    response=requests.get(url)
    if response.status_code==200:
        data=response.json()
        st.subheader(f"{book} {chapter} : {verse}")
        print("verses",book,chapter,verse)
        st.write(data["text"])
    else:
        print("requesrt failed")
        st.error(f"Failed with status code: {response.status_code}")

def bible_chapter(book,chapter):
    url= f"https://cdn.jsdelivr.net/gh/wldeh/bible-api/bibles/en-kjv/books/{book}/chapters/{chapter}.json"
    response=requests.get(url)

    if response.status_code==200:
        print("request successfull")
        data=response.json()
        st.subheader(f"{book} {chapter}")
        print("chapters",book,chapter)
        for i in data["data"]:
            st.write(i["text"])
    else:
        print("requesrt failed")
        st.error(f"Failed with status code: {response.status_code}")



bo=["genesis","exodus","leviticus","numbers","deuteronomy","joshua","judges","ruth","ezra","nehemiah","esther","job","psalms","proverbs","ecclesiastes","isaiah","jeremiah","lamentations","ezekiel","daniel","hosea","joel","amos","obadiah","jonah","micah","nahum","habakkuk","zephaniah","haggai","zechariah","malachi","matthew","mark","luke","john","acts","romans","galatians","ephesians","philippians","colossians","titus","philemon","hebrews","james","jude","revelation"]

book=random.choice(bo)
chamax=(theser(f"{book}","Chapters"))
chapter=str(random.randint(1,chamax))
# versmax=(theser(book,f"Chapter {chapter}"))
# verse=str(random.randint(1,versmax))


st.title("Bible Search")
boo=st.selectbox("Select the book name: ",bo)
chap=str(int(st.number_input("Enter the Chapter number",min_value=0,max_value=160,step=1)))
ver=str(int(st.number_input("Enter the verse number",min_value=0,max_value=100,step=1)))
if st.button("Search"):
    if chap != "0":
        if ver != "0":
            bible_verse(boo,chap,ver)
        else:
            bible_chapter(boo,chap)
    else:
        print("Request failed please enter the chapter number")
        st.error("Request failed please enter the chapter number")


st.title("Random Bible Chapters")
if st.button("Chapter"):
    bible_chapter(book,chapter)

st.title("Random Bible Verses")
if st.button("Verse"):
    books,chapters,verses=versess()
    bible_verse(books,chapters,verses)


    # https://cdn.jsdelivr.net/gh/wldeh/bible-api/bibles/${version}/books/${book}/chapters/${chapter}/verses/${verse}.json
    # version: The Bible version (e.g., en-asv, en-kjv)
    # book: The book of the Bible (e.g., genesis, exodus)
    # chapter: The chapter number
    # verse: The verse number

    