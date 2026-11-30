#!/usr/bin/env python3
# concatenates the generator parts (kept in several files so edits stay small)
import os
R=os.path.dirname(os.path.abspath(__file__))
src='\n'.join(open(os.path.join(R,f)).read() for f in ['b1_core.py','b2_layout.py','b3_pages.py','b4_main.py'])
exec(compile(src.replace("if __name__=='__main__': main()","main()"),'build','exec'),{'__file__':os.path.join(R,'build.py'),'__name__':'build'})
