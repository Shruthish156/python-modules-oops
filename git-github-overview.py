#GIT  and GITHUB overview#
#========================================================================================================
#GIT:
#1.git it is distributed version control sysytem.
#2.it helps to manage and track and save the documentation and files or folder over period of time.
#3.it is open source and software tools
#4.it work in local computer and run without internet

#GITHUB:
#1.git is platform and website
#2.it helps to store the project,filer,folder properly and share our code with others
#3.collaborate with developers and programmers
#4.it work on cloud and need internet 

#REPOSITORY#
#it means it is type of project folder where git track the files,codes and others

#Commits: it is use to give or add message to the perticular project,files 
#it move from staging area to local repository when we add commit 

#Add : mainly for stagging the files.it is also move from working directory to staging area 

#WORLFLOW of git#
#step 1: working directory(current working site like vs code or any use git init (initialisation))
#step 2: staging area ( use git add . or git add <file or project name>)
#step 3 :local repository (use commit -m "send message")
#step 4: remote repository (also called ad github use git push -u origin main(default branch))
#========================================================================================================
#How to use command

#1.How to push small normal files to github
#git init
#git add first.py
#git commit -m "welcome to git and github"
#git remote add origin <copy repo url> (it is not mandatory)
#git push -u origin main (pushed to github)
#========================================================================================================
#2.How to create new branch and push

#first check current branch use git branch and status checking use git status
#git switch -c feature/add-new (it it create new branch .If adding features  use feature/,fixing bux use fix/,if production fix hotfix/)
#same flow use git add ,git commit and git push -u origin <newly created branch name>  
#after push .In main branch it show another created new branch
#=======================================================================================================
#3.How to merge another branch with main branch
#merge : combinig of the two or more branch without changing the existed commits

#way 1 :use command
#check the branch name and switch the main or master branch
#create a new branch use git switch -c features/new-file
#git add,git commit and then switch main or master branch
#git merge <newly created branch name>

#Way 2:in github rais PR (best way in team collaboration)always prefer this one only
#1.first switch main then create new branch
#2.git add and git commit and then git push -u origin <newly created branch>
#3.after open the repo it show compare and PR click on that
#4.clik on the PR 
#5.pull request raising
#6.then base branch must be : main and compare branch is : newly created branch 
#7.enter description then clicked on merge 
#after that branch code is move on to main barnch that is merging(we can do in our laptop)
#NOTE : if work with teammates same follow but main leader or any person will approve that code then we can merge without approved not merge
#we we work with team we push diffrent features in one repo must we do clone like use command like this ::
#git clone <paste that repo url >
# cd <enter repo name> then create new branch,add,commit ,push
#========================================================================================================
#stash

#stash means temporary saved uncommited changes.we can jump into another work or task or branch later we can resume the previous work
#steps:
#1.create new file and write code
#2.git add 
#3.git stash push -m "send message"(it temporarly save the message)
#4.switch to another branch or existing branch
#5.completion that work and push
#6.git stash apply or use git stash pop(resume the first work )
#git stash apply : it is restore the unsaved commit from stash into working directly and keep stay stash entries in the list
#git stash pop : it is also restore the unsaveed commit from stash but not keep stash entries in list

#how to check the stash list
#git stash list (it give all stash entry list)
#=========================================================================================================
#cherry-pick

#cherry-pick means : adding one branch exact commit to the another branch
#steps 
#1.git branch (check current branch)
#2.git switch main
#3.git switch -c feature/new-branch
#4.git add 
#5.git commit and create another file we can do same add,commit
#6.git log --oneline (use for all commits check in oneline)
#7.copy the commit id based on commiting message
#8.switch main branch
#9.git cherry-pick <paste id>
#10.after that exact cobe and file is come to main branch (this is cherry pick)
#========================================================================================================
#revert 

#revert means: undo the changes introduced by previous commit by creating new file
#it mens : it does not remove/delete the previous commit it only undo it 

"""In real case : in website application three features are there like login,withdraw,deposit
n production timings error occur in deposit feature" we do only that feature we fix the error not all so use 
revert
"""
#steps involve
#1.switch another branch 
#git switch -c feature/branch
#2.git log --oneline(find the commits)
#3.git revert <paste commmit id>
#4.after revert is automatically delete the code but not delete the commit
#5.fix error and push 
#6.git push -u origin <newly created branch>
#=========================================================================================================
#how to check the author and commit and pertcular date
#git log --oneline
#git show <paste commit id>
#another method : git log -n 1 <paste commit id>
#========================================================================================================
#tags

#tage means give version for the perticular commit
#steps involve:
#1.git init
#2.git add and git commit 
#3.create tag use git tag v1.0 (it represent the version one)
#4.git push -u origin main(for code push)
#5.git push origin <tag name>(v1.0,v2.0)   """do both steps first code then tag push"
#checking tag use commit like this git tag
=========================================================================================================
#how to access the code from github to our local computer 

#step 1:git fetch origin 
#step2:git switch -c feature/add origin/feature/add(another person branch) (if another person already created and pushed like feature add )
#if they created fix/branch 
#git switch -c fix/branch origin/fix/branch
========================================================================================================
#important commands

#git init (initialising the empty file)
#git add .(stagged all files exist in folder)  OR  git add <file name>
#git commit -m <send message>
#git push -u origin main
#git log -5 --oneline (check latest 5 commits in one line)
#git log <branch name> -5 (check the perticular branch latest commits)
#git config --global user.name <enter user name within double quote>  (git detect who you are)
#git config --global user.email <enter email within double quote>
#git show <commit id> (author date commits and time)
#git push --force-with-lease-origin main (if errro occur forcebly push sage way no problem)
#git branch -d <branch name> delete branch in our local computer
#git push origin --delete <enter branch name> delete branch in our github except main(default)
#git branch (check the which branch we ae currently working)
#git status 
#git switch -c <enter new branch name> (new branch creating)
#git pull origin main
