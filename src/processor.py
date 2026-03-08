def filter_merchandise_claims(data_list):
return [item for item in data_list if item['type'] == 'Merchandise_Complaint']