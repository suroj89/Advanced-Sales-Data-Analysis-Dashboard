const options = {
responsive:true,
maintainAspectRatio:false
};

new Chart(document.getElementById("regionChart"),{
type:"bar",
data:{
labels:regionLabels,
datasets:[{label:"Sales by Region",data:regionValues}]
},
options:options
});

new Chart(document.getElementById("categoryChart"),{
type:"pie",
data:{
labels:categoryLabels,
datasets:[{data:categoryValues}]
},
options:options
});

new Chart(document.getElementById("monthlyChart"),{
type:"line",
data:{
labels:monthLabels,
datasets:[{label:"Monthly Sales",data:monthValues}]
},
options:options
});

new Chart(document.getElementById("productChart"),{
type:"bar",
data:{
labels:productLabels,
datasets:[{label:"Top Products",data:productValues}]
},
options:options
});