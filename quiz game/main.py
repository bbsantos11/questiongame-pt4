import pgzrun

WIDTH=800
HEIGHT=500

question_index=0

#welcome box
welcome_box=Rect(0,0,800,60)
welcome_box.move_ip(0,10)
q1=1
q11=11
message=f"Welcome to the Quiz Game! Q: {q1}/{q11}"


#question boxes
question=Rect(0,0,550,150)
question.move_ip(10,80)

# time box
timer_box=Rect(0,0,150,150)
timer_box.move_ip(600,80)

#skip_box
skip_box=Rect(0,0,150,200)
skip_box.move_ip(600,240)

#answer 
ans1=Rect(0,0,200,90)
ans1.move_ip(30,240)

ans2=Rect(0,0,200,90)
ans2.move_ip(300,240)

ans3=Rect(0,0,200,90)
ans3.move_ip(30,340)

ans4=Rect(0,0,200,90)
ans4.move_ip(300,340)

answer_boxes=[ans1,ans2,ans3,ans4]

#questions
questions_list=[]
questioncount=0
def readingthequestions():
	global questioncount
	file=open(r"C:\\Users\\Danilo\\Desktop\\python game developmant pt 1\\quiz game\\question.txt","r")
	content=file.read()
	for question in content:
		questions_list.append(question)
		questioncount=questioncount+1
	file.close()


def read_next_question():
	global question_index
	question_index=question_index+1
	return questions_list.pop(0).split(",")


def draw():
	global message
	screen.draw.filled_rect(welcome_box,"white")
	screen.draw.filled_rect(question,"blue")
	screen.draw.filled_rect(timer_box,"yellow")
	screen.draw.filled_rect(skip_box,"green")
	
	for answers in answer_boxes:
		screen.draw.filled_rect(answers,"orange")

	screen.draw.textbox(
		"Skip", skip_box, color="white", angle=-90)
	
	screen.draw.textbox(message,welcome_box,color="black")

	screen.draw.textbox(
		question_1[0].strip(),question,color="white")

def welcomebox():
	global welcome_box
	welcome_box.x=welcome_box.x-2
	if welcome_box.x<-800:
		welcome_box.x=800
	

def update():
	welcomebox()
	
readingthequestions()
question_1=read_next_question()
pgzrun.go()