Progress 

Module 01 – Repository Setup
 git init
 git clone <url>
 git config
 git remote -v
 git remote add origin <url>
 git status
 git help <command>

Module 02 – Staging and Commits
 git add .
 git add <file>
 git commit -m "message"
 git commit -am "message"
 git diff
 git diff --staged
 git restore --staged <file>

Module 03 – Branch Management
 git branch
 git branch <name>
 git switch <branch>
 git switch -c <branch>
 git checkout <branch>
 git checkout -b <branch>
 git branch -D <branch>

Module 04 – Merge and Rebase
 git merge <branch>
 git merge --abort
 git rebase <branch>
 git rebase -i <base>
 git rebase --continue
 git rebase --abort
 git mergetool

Module 05 – Remote Operations
 git fetch
 git remote prune origin
 git push --force-with-lease
 git push -u origin <branch>
 git push
 git pull --rebase
 git pull

Module 06 – History and Inspection
 git log
 git log --oneline
 git log --graph
 git show
 git diff HEAD
 git blame <file>
 git shortlog

Module 07 – Undo and Recovery
 git restore <file>
 git revert <commit>
 git reset --soft <commit>
 git reset --mixed <commit>
 git reset --hard <commit>
 git reflog
 git checkout <commit> -- <file>

Module 08 – Stash and Temporary Work
 git stash
 git stash push
 git stash list
 git stash show
 git stash pop
 git stash apply
 git stash drop

Module 09 – Commit Management
 git commit --amend
 git cherry-pick <commit>
 git rebase -i HEAD~N
 git merge --squash <branch>
 git tag <name>
 git tag -a <name> -m "message"
 git describe

Module 10 – Advanced Git
 git submodule
 git worktree
 git bisect
 git clean -fd
 git grep <pattern>
 git archive
 git fsck
