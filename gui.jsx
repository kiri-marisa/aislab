import React from "react";
import axios from "axios";
import { API_URL } from "./constants";

class CityWeatherForm extends React.Component {
  constructor(props) {
    super(props);
    this.state = { temperatureC: "", pressure: "", cityId: 1 };
  }

  updateData = (event) => {
    event.preventDefault();
    const { temperatureC, pressure, cityId } = this.state;
    axios.put(API_URL, {
      temperature_c: parseFloat(temperatureC),
      pressure: parseInt(pressure),
      city_id: cityId
    })
    .then(response => console.log("Updated:", response.data))
    .catch(error => console.error("Error:", error));
  };

  render() {
    return (
      <form onSubmit={this.updateData}>
        <label>Temperature, °C:</label>
        <input type="text" onChange={e => this.setState({temperatureC: e.target.value})}/><br/>
        <label>Pressure, mmHg:</label>
        <input type="text" onChange={e => this.setState({pressure: e.target.value})}/><br/>
        <input type="submit" value="Update data"/>
      </form>
    );
  }
}
