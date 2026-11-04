ModularBeesOptimizer is a website I created to solve my own needs, being that I didn't want to manually calculate the BPS for each given hive configuration and how many bees I needed for my output. This started out all in Python a couple months ago, but as I just got back into a new playthrough,
I wanted to create something that was substantially easier than reading terminal output every 15 zeptoseconds. 


Yes, the page does load slowly on first startup. That's mainly because the site is downloading two Python modules that I use, `numpy` and `pandas`, so it can run the code in your browser. Technically I could solve this issue by 
refactoring the code to not use NumPy or Pandas, but that's a fucking nightmare and I don't want to do that so suck it up buttercup.

---

Some things to note:
There is functionality that allows you to calculate the estimated items per second, minute, and hour based on your ModularBees configuration and the amount of the bee in question. I "built" this dataset
by just having Claude compile all the resource information from ProductiveBees' json files, _specifically_ from ATM10. 


For bees that have a probability-based output or range-based, I just take the average and use that as the expected result. For example, if a bee gives between 4 and 8 certus quartz crystals, the calculator will use 6 ($\frac{4+8}{2}$) in the corresponding calculations. 


 
---
AI Usage: All the backend code is mine, but because I literally despise JavaScript (and TypeScript) with a passion, I had Claude work on the UI. Consequentially, there may be some UI bugs I'm not aware of, but I've been using this exact site extensively throughout my playthrough, and haven't found any 
_glaring_ issues yet. 

It is normal to have security concerns when LLMs and JavaScript are involved; I am using Pyodide run the code for the site, which runs WebAssembly inside a browser sandbox. 

Basically, I can't do shit to your files, and I don't store anything using local or session storage.
The biggest concern would be a package itself being compromised, but I've added an SRI hash to try to minimize this possibility. 
