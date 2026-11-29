"""Plot measured electrochemical sweeps without reference/baseline correction."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]
fig,ax=plt.subplots(figsize=(10,6),layout='constrained')
colors=['#b6c8d4','#7eabb5','#3d8d9a','#176479','#17324d']
for conc,c in zip(['0.5','1.0','2.0','4.0','5.0'],colors):
    df=pd.read_csv(R/f'data/cv_{conc}mM.csv')
    ax.plot(df.voltage_export,df.current_export,color=c,lw=.8,alpha=.8,label=f'{conc} mM')
ax.set(title='Graphene electrodes | Concentration-dependent response',xlabel='Applied potential (instrument scale)',ylabel='Current response (instrument scale)')
ax.spines[['top','right']].set_visible(False);ax.grid(alpha=.15);ax.legend(title='Concentration',frameon=False)
fig.text(.5,-.015,'Electrochemical response across repeated potential sweeps',ha='center',fontsize=9)
fig.savefig(R/'assets/electrochemical-sweeps.png',dpi=180,bbox_inches='tight');plt.close(fig)
print('Reproduced all five concentration traces without smoothing or baseline correction.')
