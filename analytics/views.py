from django.shortcuts import render
from .forms import UploadForm
import pandas as pd
import matplotlib.pyplot as plt
import io,base64
# Create your views here.
def Upload_file(request):
    if request.method == 'POST':
        form = UploadForm(request.POST,request.FILES)
        if form.is_valid():
            sales_file=form.save()
            df=pd.read_csv(sales_file.file)
            columns=df.columns.to_list()
            df.columns=df.columns.str.strip()
            print(columns)
            df['turnover']=pd.to_numeric(df['turnover'],errors='coerce')
            kpis={}
            #Total and avg sales
            if 'turnover' in columns:
                kpis['total_sales']=df['turnover'].sum()
                kpis['avg_sales']=df['turnover'].mean()
            #Unique customers
            if 'Purchase Address' in columns:
                kpis['unique_customers']=df['Purchase Address'].nunique()
            #Top 5 products by sales
            if 'Product' in columns and 'turnover' in columns:
                kpis['top_5_products']=df.groupby('Product')['turnover'].sum().nlargest(5).to_dict()
                print(kpis['top_5_products'])
            #Monthly sales Trend
            if 'Order Date' in columns and 'turnover' in columns:
                df['Order Date']=pd.to_datetime(df['Order Date'],errors='coerce')
                monthly_sales=df.groupby(df['Order Date'].dt.to_period('M'))['turnover'].sum()
                kpis['monthly_sales']=monthly_sales.to_dict()
                print(kpis['monthly_sales'])
            #Dashboardplots
            #Top 5 products
            fig,axs = plt.subplots(1,3,figsize=(18,5))
            products=list(kpis['top_5_products'].keys())
            sales=list(kpis['top_5_products'].values())
            axs[0].bar(products,sales)
            axs[0].set_title('Top Five Products by Sales')
            axs[0].set_xlabel('Products')
            axs[0].set_ylabel('Sales')
            #Monthly sales
            months=[str(m) for m in kpis['monthly_sales'].keys()]
            monthly_sales=list(kpis['monthly_sales'].values())
            axs[1].plot(months,monthly_sales,marker='*')
            axs[1].set_title('Monthly Sales Trend')
            axs[1].set_xlabel('Months')
            axs[1].set_ylabel('Sales')
            # Margin Vs Turnover
            if 'margin' in columns and 'turnover' in columns:
                axs[2].scatter(df['turnover'],df['margin'])
                axs[2].set_title('Margin vs Turnover')
                axs[2].set_xlabel('Turnover')
                axs[2].set_ylabel('Margin')
            #saving plot to base64
            buf=io.BytesIO()
            plt.tight_layout()
            plt.savefig(buf,format='png')
            buf.seek(0)
            image=base64.b64encode(buf.getvalue()).decode('utf-8')
            buf.close()
            kpis_safe={}
            for key,value in kpis.items():
                if isinstance(value,dict):
                    kpis_safe[key]=list(value.items())
                else:
                    kpis_safe[key]=value
            return render(request,'analytics/success.html',{'file':request.FILES['file'],
                                                            "columns":columns,
                                                            "kpis":kpis_safe,
                                                            "chart":image,})
    else:
        form=UploadForm()
    return render(request,'analytics/upload.html',{'form':form})