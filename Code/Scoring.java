public class Scoring{
    //Accept array of filtered items and item being compared to
    public Records[] Scorer(Records[] matches, Records to_be_compared){
        //Assign each item their similarity scores
        //Filter items with similarity scores lower than required threshold
        //pass on array with qualified scores
        return matches;
    }

    //returns points between 0 and 1 based on the distance of the locations
    //of first and second. Need to develop distance table to calculate scores
    private int loc_compare(Records first, Records second){
        return 0;
    }
    
    //Returns points between 0 and 1 based on how the color fields of second and
    //first are. Need to develop basic color distance table
    private int color_compare(Records first, Records second){
        return 0;
    }

    //Returns points between 0 and 1 based on the distance between the dates
    //of first and second. Need to decide how to implement dates before
    //working on this function
    private int date_compare(Records first, Records second){
        return 0;
    }

    //Returns points between 0 and 1 based on ________ of 
    //the descriptions of first and second. 
    private int description_compare(Records first, Records second){
        int wordAmount = 1 / first.description.length ;
        for(int i = 0; i < first.description.length - 1; i++){
            for (int j = 0; j < second.description.length - 1; j++){

            }
        }
        return 0;
    }

    //Returns points between 0 and 1 based on _________ of
    //UF of first and second
    private int UF_compare(Records first, Records second){
        return 0;
    }

}