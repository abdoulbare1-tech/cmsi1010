## This is lab12
We’ve covered:

That the shapes of nature are represented with fractals
How to create and enter a virtual environment
pip install
Installing and using the Tree library from PyPI
The RGB Color system

Challenges Completed

Challenge 1: Investigate the Sigma Parameter

Experimented with different values of the sigma parameter in the Tree initializer.

Discovered that sigma takes a tuple containing two values.

Found in the source code that sigma[0] controls random variation in branch lengths.

Found that sigma[1] controls random variation in branch angles.

Learned that the gauss() function creates random variations using a Gaussian distribution.

Tested (0.1, 0.1) and (0.5, 0.5) and compared the resulting trees.

What I Learned

The sigma parameter adds randomness to tree growth. This makes branches look less predictable and more natural. Smaller values create less variation, while larger values create more variation. Too much randomness can make a tree look messy or unrealistic.

The source code comments in the Tree initializer explain that sigma contains the branch and angle values. The methods __get_total_length() and __get_total_angle() show exactly how these values are used.