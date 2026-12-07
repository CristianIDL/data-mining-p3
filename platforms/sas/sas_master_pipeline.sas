/* ============================================================================
   SAS Studio (OnDemand for Academics) - Script Maestro Vertical
   Sube los archivos CSV a tu carpeta en SAS Studio y ajusta la ruta WORKDIR.
   ============================================================================ */

%let WORKDIR = /home/u00000000/practica3; /* <-- CAMBIA ESTO POR TU RUTA EN SAS ODA */

/* 1. IMPORTACIÓN DE DATASETS (Parte 4) */
PROC IMPORT DATAFILE="&WORKDIR/adult_train_80_20.csv" OUT=work.adult_train DBMS=CSV REPLACE; GETNAMES=YES; RUN;
PROC IMPORT DATAFILE="&WORKDIR/adult_test_80_20.csv"  OUT=work.adult_test  DBMS=CSV REPLACE; GETNAMES=YES; RUN;
PROC IMPORT DATAFILE="&WORKDIR/wine_train_80_20.csv"  OUT=work.wine_train  DBMS=CSV REPLACE; GETNAMES=YES; RUN;
PROC IMPORT DATAFILE="&WORKDIR/wine_test_80_20.csv"   OUT=work.wine_test   DBMS=CSV REPLACE; GETNAMES=YES; RUN;
PROC IMPORT DATAFILE="&WORKDIR/wholesale_customers.csv" OUT=work.wholesale DBMS=CSV REPLACE; GETNAMES=YES; RUN;

/* 2. PREPROCESAMIENTO ESENCIAL (Parte 5) */
/* Estandarización Z-Score sobre Wholesale */
PROC STDIZE DATA=work.wholesale METHOD=STD OUT=work.wholesale_std;
    VAR Fresh Milk Grocery Frozen Detergents_Paper Delicassen;
RUN;

/* 3. CLASIFICACIÓN - ADULT 80/20 (Parte 6) */
/* 3a. Regresión Logística */
PROC LOGISTIC DATA=work.adult_train;
    CLASS workclass education marital_status occupation relationship race sex native_country / PARAM=REF;
    MODEL income(EVENT='>50K') = age fnlwgt education_num capital_gain capital_loss hours_per_week
                                 workclass education marital_status occupation relationship race sex;
    SCORE DATA=work.adult_test OUT=work.pred_logistic OUTROC=work.roc_logistic;
RUN;

/* 3b. Árbol de Decisión (HPSPLIT) */
PROC HPSPLIT DATA=work.adult_train SEED=42;
    CLASS workclass education marital_status occupation relationship race sex native_country income;
    MODEL income(EVENT='>50K') = age workclass fnlwgt education education_num marital_status
                                 occupation relationship race sex capital_gain capital_loss hours_per_week;
    CODE FILE="&WORKDIR/tree_score.sas";
RUN;

/* 3c. Random Forest (HPFOREST - verificar disponibilidad en tu nodo ODA) */
PROC HPFOREST DATA=work.adult_train SEED=42;
    TARGET income / LEVEL=NOMINAL;
    INPUT age fnlwgt education_num capital_gain capital_loss hours_per_week / LEVEL=INTERVAL;
    INPUT workclass education marital_status occupation relationship race sex / LEVEL=NOMINAL;
RUN;

/* 4. REGRESIÓN - WINE QUALITY 80/20 (Parte 7) */
PROC REG DATA=work.wine_train;
    MODEL quality = fixed_acidity volatile_acidity citric_acid residual_sugar chlorides
                    free_sulfur_dioxide total_sulfur_dioxide density pH sulphates alcohol;
    OUTPUT OUT=work.wine_reg_out P=pred R=resid;
RUN; QUIT;

/* 5. AGRUPAMIENTO - WHOLESALE (Parte 8) */
/* K-Means con K=3 como ejemplo (repetir para K=2,4,5,6,8,10) */
PROC FASTCLUS DATA=work.wholesale_std MAXCLUSTERS=3 MAXITER=100 OUT=work.ws_kmeans3;
    VAR Fresh Milk Grocery Frozen Detergents_Paper Delicassen;
RUN;

/* Agrupamiento Jerárquico (Ward) */
PROC CLUSTER DATA=work.wholesale_std METHOD=WARD OUTTREE=work.ws_tree NOPRINT;
    VAR Fresh Milk Grocery Frozen Detergents_Paper Delicassen;
RUN;
PROC TREE DATA=work.ws_tree NCLUSTERS=3 OUT=work.ws_hier3; RUN;
