import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
plt.rcParams['font.family']='Liberation Serif'

def box(ax,x,y,w,h,text,fc='#EAF2F8',ec='#00629B',fs=6.3,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.01,rounding_size=0.015",fc=fc,ec=ec,lw=0.8))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,fontweight='bold' if bold else 'normal',linespacing=1.15)

def arrow(ax,x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=6,lw=0.8,color='#444'))

# Figure 1: selection flow
fig,ax=plt.subplots(figsize=(3.35,3.8),dpi=300)
ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
B=[(0.83,'Consensus, topic search (tool-reported)\n3.6 million records; 468 eligible;\n122 included; 51 cited',0),
   (0.63,'Consensus, two targeted briefs (tool-reported)\n1.45 million records; 171 eligible;\n40 included; 19 cited in the first',0),
   (0.43,'Eight other platforms: Google Scholar, Crossref,\nEurope PMC, ERIC, DOAJ, IEEE Xplore, Portuguese\nrepositories, web and regulator pages;\narXiv for discovery only',0),
   (0.23,'Verification against Crossref, publisher and\nrepository records; relevance pass removed 16 of 48;\ntwo unreviewed preprints excluded',1),
   (0.02,'Core corpus: n = 30\n21 peer-reviewed, 1 practitioner report,\n6 policy documents, 2 sector surveys',2)]
cols=[('#EAF2F8','#00629B'),('#FDF2E0','#B7791F'),('#E3F4E1','#2F7D32')]
for y,t,c in B:
    box(ax,0.05,y,0.9,0.15,t,fc=cols[c][0],ec=cols[c][1],fs=5.8,bold=(c==2))
for y in [0.83,0.63,0.43,0.23]: arrow(ax,0.5,y,0.5,y-0.05)
fig.savefig('fig/fig1.png',bbox_inches='tight',pad_inches=0.03)

# Figure 2: capacity framework
fig,ax=plt.subplots(figsize=(3.35,3.3),dpi=300)
ax.set_xlim(0,1);ax.set_ylim(0,1);ax.axis('off')
items=[('1  Literacy frameworks\nsensing: what to learn'),
       ('2  Staff capability\ntransforming: skills, workload'),
       ('3  Governance and policy\nseizing: rules, review'),
       ('4  Pedagogy and assessment\ntransforming: tasks, tutors'),
       ('5  Equitable infrastructure\nseizing: access, licences')]
ys=[0.82,0.64,0.46,0.28,0.10]
for t,y in zip(items,ys):
    box(ax,0.02,y,0.55,0.14,t,fs=6.0)
    arrow(ax,0.57,y+0.07,0.66,0.40+ (y-0.10)/0.72*0.20)
box(ax,0.66,0.34,0.32,0.32,'Adaptive\ncapacity of\nteaching',fc='#E3F4E1',ec='#2F7D32',bold=True,fs=7.0)
box(ax,0.66,0.72,0.32,0.20,'Evidence loop:\nmonitor, evaluate,\nupdate',fc='#FDF2E0',ec='#B7791F',fs=5.8)
arrow(ax,0.82,0.66,0.82,0.72)
box(ax,0.66,0.06,0.32,0.18,'Outcomes: learning,\nfairness, integrity',fc='#F3E8F7',ec='#6B3F8C',fs=5.8)
arrow(ax,0.82,0.34,0.82,0.24)
fig.savefig('fig/fig2.png',bbox_inches='tight',pad_inches=0.03)
